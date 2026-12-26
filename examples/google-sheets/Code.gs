/** @OnlyCurrentDoc */
// In a private blank Google Sheet, paste into Extensions → Apps Script, save, then reload the sheet.
// Use WeChat articles → Set or replace API key. Each update checks the feed and uses a fresh D2 budget.
// 贴进一张私人空白 Google 表格的「扩展程序 → Apps 脚本」，保存，刷新表格。
// 用「公众号追新」菜单填 Key。每点一次更新都会查列表，按 B2 起算，D2 限这一次。
const zh = /^zh/i.test(Session.getActiveUserLocale() || '');
const say = (english, chinese) => zh ? chinese : english;
const TAB = say('WeChat articles', '公众号追新');
const OTHER_TAB = say('公众号追新', 'WeChat articles');
const ZH_HEADER = ['公众号全名或微信号', '本次进度', '文章编号', '标题', '发布时间（北京）', '号名', '原文链接'];
const EN_HEADER = ['Full name or WeChat ID', 'Update status', 'Article ID', 'Title', 'Published (Beijing)', 'Account', 'Article link'];
const HEADER = say(EN_HEADER, ZH_HEADER);
const INTRO = say('Set your API key in the WeChat articles menu. Then enter a start date, a budget and the accounts to follow.',
  '先在「公众号追新」菜单填 Key，再填起始日、单次上限和左侧名单。');
const SEARCH = 'wechat.accounts.search';
const LIST = 'wechat_mp.accounts.articles.list';
const SOURCE = 'gh-wechat-sheet';
const KEY = 'DATAXAPI_API_KEY';

function template(book) {
  const tab = book.getSheetByName(TAB) || book.getSheetByName(OTHER_TAB);
  if (!tab) return null;
  const labels = tab.getRange('A4:G4').getDisplayValues()[0].join('|');
  return [ZH_HEADER, EN_HEADER].some(header => header.join('|') === labels) ? tab : null;
}

function headings(tab) {
  tab.setName(TAB);
  tab.getRange('A2').setValue(say('Start date (inclusive)', '起始日（含当天）'));
  tab.getRange('C2').setValue(say('Budget per run (USD)', '每次最多花多少美元'));
  tab.getRange('A3').setValue(say('Use YYYY-MM-DD in B2 and a number like 0.10 in D2. Enter one account per row from A5. Columns C–G combine articles from all accounts.',
    '蓝格填 2026-10-12、0.10 这样的值。A5 起每行一个号。右侧是合并目录，与左侧名单不按行对应。'));
  tab.getRange('A4:G4').setValues([HEADER]).setBackground('#edf0f3').setFontWeight('bold');
}

function onOpen() {
  SpreadsheetApp.getUi().createMenu(TAB)
    .addItem(say('Append new articles', '只追加新文章'), 'updateArticles')
    .addItem(say('Set or replace API key', '填入或更换 Key'), 'setKey')
    .addItem(say('Clear my API key', '清除我的 Key'), 'clearKey').addToUi();
  const book = SpreadsheetApp.getActive();
  const current = template(book);
  if (current) {
    if (current.getName() !== TAB) {
      headings(current);
      const top = current.getRange('A1');
      if (/^(先在「公众号追新」|Set your API key in )/.test(top.getDisplayValue())) top.setValue(INTRO);
    }
    return;
  }
  const tab = book.getActiveSheet();
  if (book.getSheets().length !== 1 || tab.getLastRow()) return;
  [185, 200, 235, 330, 165, 130, 210].forEach((width, i) => tab.setColumnWidth(i + 1, width));
  tab.getRange('A1:G1').merge().setValue(INTRO)
    .setWrap(true).setFontWeight('bold').setBackground('#e1f2ed');
  for (const cell of ['B2', 'D2']) tab.getRange(cell).setNumberFormat('@').setBackground('#e8f1ff').setFontColor('#134fa4');
  tab.getRange('A3:G3').merge();
  headings(tab);
  tab.getRange('A5:A').setNumberFormat('@').setFontColor('#134fa4');
  tab.setFrozenRows(4);
  tab.setRowHeights(1, 4, 32);
  tab.getRange('B2').activate();
}

function setKey() {
  const ui = SpreadsheetApp.getUi();
  const input = ui.prompt(say('DataXAPI key (visible as you type)', 'DataXAPI Key（输入可见）'),
    say('Only enter a key in your private sheet. Get yours at https://dataxapi.com/signin/?button=', '只在自己的私人表里填写。取 Key 请到 https://dataxapi.com/zh/signin/?button=') + SOURCE, ui.ButtonSet.OK_CANCEL);
  const value = input.getResponseText().trim();
  if (input.getSelectedButton() === ui.Button.OK && value) {
    PropertiesService.getUserProperties().setProperty(KEY, value);
    SpreadsheetApp.getActive().toast(say('API key saved in your user properties for this script.', '已保存到你个人的脚本属性。'));
  }
}

function clearKey() {
  PropertiesService.getUserProperties().deleteProperty(KEY);
  SpreadsheetApp.getActive().toast(say('Your API key has been cleared.', '已清除你的 Key。'));
}

function updateArticles() {
  const key = PropertiesService.getUserProperties().getProperty(KEY);
  if (!key) throw new Error(say('Use WeChat articles → Set or replace API key first.', '先在「公众号追新」菜单填 Key。'));
  runSheet(key);
}

function request(path, key, price) {
  const headers = { 'X-Source': SOURCE };
  if (key) {
    headers.Authorization = 'Bearer ' + key;
    headers['X-Max-Price'] = price;
    headers['Idempotency-Key'] = Utilities.getUuid();
  }
  const response = UrlFetchApp.fetch('https://api.dataxapi.com/v1/' + path, {
    headers, muteHttpExceptions: true, followRedirects: false
  });
  return JSON.parse(response.getContentText());
}

// 按百万分之一美元累加。金额读不清时停止，不把未知扣费写成 0。
function micros(value) {
  if (!/^\d+(?:\.\d{1,6})?$/.test(String(value))) return null;
  const amount = Math.round(Number(value) * 1000000);
  return Number.isSafeInteger(amount) ? amount : null;
}

function beijing(t) {
  return new Date(t + 8 * 3600000).toISOString().slice(0, 19).replace('T', ' ');
}

function textCell(s) {
  return /^[\s]*[=+@-]/.test(s) ? "'" + s : s;
}

function runSheet(key) {
  const lock = LockService.getDocumentLock();
  if (!lock.tryLock(1000)) throw new Error(say('An update is already running. Wait for it to finish.', '本表正在更新，请等这一轮结束。'));
  try {
    const tab = template(SpreadsheetApp.getActive());
    if (!tab) throw new Error(say('Install in a blank spreadsheet. Keep the tab name and row 4 headings intact.', '请在空白表安装，保留工作表名和第 4 行表头。'));
    const summary = tab.getRange('A1');
    const since = tab.getRange('B2').getDisplayValue().trim();
    const limit = micros(tab.getRange('D2').getDisplayValue().trim());
    const date = Date.parse(since + 'T00:00:00+08:00');
    if (!/^\d{4}-\d\d-\d\d$/.test(since) || !Number.isFinite(date) || beijing(date).slice(0, 10) !== since || date > Date.now())
      return summary.setValue(say('Enter a valid date in B2 (YYYY-MM-DD), no later than today in Beijing. No calls made.', 'B2 填有效起始日，格式如 2026-10-12，不能晚于北京今天。没有调用。'));
    if (!limit) return summary.setValue(say('Enter a positive USD budget in D2, e.g. 0.10. No calls made.', 'D2 填大于 0 的美元金额，如 0.10。没有调用。'));

    const rows = tab.getRange(5, 1, Math.max(1, tab.getLastRow() - 4), 7).getDisplayValues();
    const names = rows.map(row => row[0].trim());
    if (!names.some(Boolean) || names.some(name => /^dx_/i.test(name)))
      return summary.setValue(say('Enter accounts from A5. Use the menu for keys. Revoke any key pasted into a cell. No calls made.', 'A5 起只填公众号。Key 请用菜单填，误贴过请撤销该 Key。没有调用。'));
    const known = new Set();
    let last = 4;
    rows.forEach((row, i) => {
      if (row[2]) known.add(row[2]);
      if (row.slice(2).some(Boolean)) last = i + 5;
    });
    const progress = tab.getRange(5, 2, rows.length, 1);
    progress.clearContent();
    const memory = PropertiesService.getDocumentProperties();
    track(names, since, limit, known, memory, (path, price) => request(path, price ? key : null, price), {
      log: message => {
        summary.setValue(message);
        tab.setRowHeight(1, 32 * Math.ceil(message.length / 86));
        SpreadsheetApp.flush();
      },
      status: (i, message) => tab.getRange(i + 5, 2).setValue(message).setWrap(true),
      append: articles => {
        if (!articles.length) return;
        if (last + articles.length > tab.getMaxRows()) tab.insertRowsAfter(tab.getMaxRows(), last + articles.length - tab.getMaxRows());
        tab.getRange(last + 1, 3, articles.length, 5).setNumberFormat('@').setValues(articles).setWrapStrategy(SpreadsheetApp.WrapStrategy.CLIP);
        tab.getRange(last + 1, 4, articles.length, 1).setWrap(true);
        SpreadsheetApp.flush(); // 写入成功后才允许推进该号的位置
        last += articles.length;
      }
    });
  } finally {
    lock.releaseLock();
  }
}

function track(names, since, limit, known, memory, get, output) {
  const started = Date.now(), prices = new Map(), done = new Map();
  const pending = new Set(names.filter(Boolean));
  let added = 0, spent = 0, stop = '', unknown = false;
  const summary = () => say('Added ' + added + ' · ', '新增 ' + added + ' 篇 · ') +
    (unknown ? say('Confirmed $', '已确认 $') : say('Spent $', '本次 $')) + (spent / 1000000) +
    (unknown ? say(' (check usage for the last call)', '，最后一笔待核对用量') : '') +
    say(' · Incomplete accounts — ', ' · 未接上 ') + ([...pending].join(say(', ', '、')) || say('none', '无'));
  function call(endpoint, params) {
    if (Date.now() - started > 240000) throw new Error(stop = say('Near the script time limit', '接近运行时限'));
    if (!prices.has(endpoint)) {
      let price;
      try { price = String(get('catalog/capabilities/' + endpoint).data.capability.pricing.max_charge); } catch (_) {}
      if (!micros(price)) throw new Error(stop = say('Price unavailable', '暂时读不到单价'));
      prices.set(endpoint, price);
    }
    const price = prices.get(endpoint);
    if (micros(price) > limit - spent) throw new Error(say('Not enough budget left', '剩余额度不够这一步'));
    const query = Object.keys(params).map(k => k + '=' + encodeURIComponent(params[k])).join('&');
    let reply;
    try { reply = get(endpoint.replace(/\./g, '/') + '?' + query, price); } catch (_) {}
    const amount = reply && reply.code === 'ok' ? micros(reply.meta?.billing?.amount)
      : reply?.charged === false && reply.retry !== 'same_key' ? 0 : reply?.charged === true ? micros(reply.amount) : null;
    if (amount === null) {
      unknown = true;
      throw new Error(stop = say('Charge unconfirmed', '扣费未确认'));
    }
    spent += amount;
    if (reply.code !== 'ok') {
      if (/^(unauthorized|forbidden|insufficient_balance|account_suspended|key_|rate_limited|run_budget_exceeded)/.test(reply.code))
        stop = reply.code;
      throw new Error(/^[a-z_]+$/.test(reply.code) ? reply.code : say('Check usage', '请核对用量'));
    }
    if (!Array.isArray(reply.data?.items) || reply.meta?.result_status === 'partial') throw new Error(say('Incomplete results', '结果不完整'));
    return reply;
  }

  function read(name) {
    if (name.length > 64) throw new Error(say('Use the full name or WeChat ID', '请填全名或微信号'));
    const alias = 'name:' + name;
    let id = memory.getProperty(alias);
    if (!id) {
      const hits = call(SEARCH, { query: name }).data.items.filter(x => x.id && (x.name === name || x.username === name));
      if (hits.length !== 1) throw new Error(say('No unique match. Try the exact WeChat ID.', '未唯一匹配，换完整微信号'));
      id = hits[0].id;
      memory.setProperty(alias, id);
      memory.setProperty('label:' + id, hits[0].name || name);
    }
    if (done.has(id)) return done.get(id);
    const position = 'head:' + id + ':' + since;
    const head = memory.getProperty(position);
    const label = memory.getProperty('label:' + id) || name;
    let cursor = '', first = '', reached = false;
    const cursors = new Set();
    do {
      const reply = call(LIST, cursor ? { id, cursor } : { id });
      const rows = [], batch = new Set();
      for (const article of reply.data.items) {
        const time = Date.parse(article.published_at);
        if (!article.id || !Number.isFinite(time) || !article.title || !/^https?:\/\/mp\.weixin\.qq\.com\//i.test(article.url)
            || (article.author?.id && article.author.id !== id)) throw new Error(say('Missing article details or wrong account', '文章字段不全或号不符'));
        const date = beijing(time);
        if (date.slice(0, 10) < since) { reached = true; continue; }
        if (!first) first = article.id;
        if (article.id === head && known.has(head)) reached = true;
        if (known.has(article.id) || batch.has(article.id)) continue;
        rows.push([textCell(article.id), textCell(article.title), date, textCell(label), article.url]);
        batch.add(article.id);
      }
      output.append(rows);
      for (const id of batch) known.add(id);
      added += rows.length;
      if (reached || reply.page?.has_more === false) break;
      cursor = reply.page?.next_cursor;
      if (!cursor || cursors.has(cursor)) throw new Error(say('Could not load the next page', '翻页中断'));
      cursors.add(cursor);
    } while (cursor);
    if (first) memory.setProperty(position, first);
    const status = head ? say('Up to date', '已接上') : say('Initial check complete', '已查到起始范围');
    done.set(id, status);
    return status;
  }

  const results = new Map();
  for (const [i, name] of names.entries()) {
    if (!name) continue;
    if (!results.has(name) && !stop) {
      output.log(say('Updating. Check usage if interrupted. · ', '更新中，若中断请核对用量 · ') + summary());
      try {
        results.set(name, read(name));
        pending.delete(name);
      } catch (error) {
        results.set(name, say('Incomplete · ', '未接上 · ') + error.message);
      }
    }
    output.status(i, results.get(name) || say('Skipped · ', '未查 · ') + stop);
  }
  output.log(summary() + (stop ? ' · ' + stop : ''));
}
