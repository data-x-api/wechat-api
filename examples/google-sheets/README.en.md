# Track multiple WeChat Official Accounts in Google Sheets

[简体中文](README.md)

Preparing a weekly China briefing? Paste a list of WeChat Official Accounts into a private Google Sheet. Each update adds new articles to the same table, shows what you spent and names any accounts it could not finish checking. You get the article ID, original title, publication time in Beijing, account name and source link. Titles stay in the original language. The sheet does not fetch full text or engagement metrics.

## What will a run cost?

Set a **budget per run** before you start. At $0.02 per [account lookup](https://dataxapi.com/apis/wechat/accounts/search/?ref=gh-wechat-sheet) and $0.02 per [page of articles](https://dataxapi.com/apis/wechat_mp/accounts/articles/list/?ref=gh-wechat-sheet), checking one page each for two new accounts costs $0.08. Next week, the sheet already knows both accounts, so one page each costs $0.04. Each extra page adds $0.02 at those rates.

The script checks current prices before calling each endpoint. **A run can cost money even if it adds no rows.** Every click starts a new budget.

## Set up the sheet once

1. On a computer, open a [blank Google Sheet](https://sheets.new/) that only you can edit. Choose **Extensions → Apps Script**. If the editor fails to open, try a browser window signed in to just one Google account.
2. Open [Code.gs](Code.gs), copy all the code and replace the default function in the editor. Save the project, return to the sheet and reload it. No deployment or local installation is needed. The script displays Chinese for Chinese Google accounts and English for other languages.
3. Choose **WeChat articles → Set or replace API key**. Google may flag your script as unverified and call it “Untitled project.” Check that the developer is your own account, the code matches what you reviewed and the only permissions are to manage spreadsheets where you installed the script and connect to external services. Stop if anything differs or your organization blocks scripts. After authorization, enter your [DataXAPI key](https://dataxapi.com/signin/?button=gh-wechat-sheet) in the prompt, never in a cell or the script.

![WeChat articles menu with options to append articles, set a key and clear it](en-options.png)

## Run your first check

| Cell | What to enter | Example |
| --- | --- | --- |
| B2 | First day to include, in Beijing time. For a weekly briefing, start seven days ago. | `2026-11-10` |
| D2 | Maximum spend for this run in US dollars, without a dollar sign | `0.10` |
| A5 down | One exact account name or WeChat ID per row | `wow36kr` in A5, `虎嗅APP` in A6 |

Choose **WeChat articles → Append new articles**. Leave the sheet alone while it runs. Columns A and B show the watchlist and progress. Columns C through G combine all articles, so an article can sit beside a different account in column A. Read column F to see who published it.

In this replay of recorded data, a deliberately small $0.04 budget covered the lookup for `wow36kr` (36氪) and one page of articles. The sheet added 12 articles and flagged 虎嗅APP as incomplete. The amounts in the screenshot are simulated. Running the same list again added zero duplicate rows.

![Twelve articles added for 36氪 and one account still incomplete after the sample budget ran out](en-articles.png)

## Update the same sheet next week

- Keep the original start date and choose **Append new articles** again. Each account starts at its newest page. The script checks back to the first article of the previous complete run, the start date or the end of the list. It matches by article ID even if the link changes. Changing the start date checks that range again and keeps existing rows.
- If an account is **incomplete**, read column B. For an ambiguous name, use the exact WeChat ID. The script remembers the original account ID and name after a successful lookup. For a budget or runtime limit, try just the unfinished accounts in column A or adjust the budget. Keep columns C through G intact. Previously checked pages can cost money again. If a run stops unexpectedly or the final charge is unknown, check your account usage before retrying.
- To schedule your own updates, first complete a manual run. In Apps Script, open **Triggers**, then add a time-driven trigger for `updateArticles`. Each run has its own D2 budget. Delete the trigger to stop. The template creates no schedule for you.

## Keep your key private

The prompt shows the key while you enter it. The script saves it in your [user properties](https://developers.google.com/apps-script/guides/properties) for this script and sends it only to `api.dataxapi.com` for data requests. Anyone who can edit the spreadsheet [can change the script](https://developers.google.com/apps-script/guides/bound), the account list and the budget. Keep the original private. To share results, copy columns C through G into another spreadsheet using **Paste values only**. The copy contains no key.

Choose **WeChat articles → Clear my API key** to remove your saved key. If you pasted it into a cell, revoke it in the DataXAPI console because the sheet's version history may retain it.
