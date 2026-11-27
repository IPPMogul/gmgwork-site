# Email Consent Kit: Useful Agents for Founders

> Internal kit, not published as is. Built for Canada's Anti-Spam Legislation (CASL) and the EU/UK GDPR. Square brackets are placeholders (see PLACEHOLDERS.md). Curly braces, such as {first name}, are merge fields that your email tool fills in.

## Defined terms

- **Commercial email**: an email that encourages people to buy something (news with offers, launch announcements, tips that promote the Plugin, the paid upgrade pitch to Free Edition users).
- **Transactional email**: an email that only completes or supports something the person already asked for (receipt, download link, update notice for a version they own, support reply).
- **Opt-in box**: a checkbox that is **unchecked by default**. The person must tick it themselves.
- **Consent record**: proof of who agreed, when, where and to what text.

## 1. Opt-in box at checkout

Place below the terms checkbox. Keep it separate: the order must go through whether or not it is ticked.

> ☐ Yes, email me tips, news and offers about Useful Agents for Founders from [Seller legal name], [address], [support email]. I can unsubscribe at any time.

If the Reseller's checkout can't show a custom marketing checkbox with this text, or can't pass the answer to your email tool, don't add buyers to the marketing list. Send them only transactional emails, and invite them to opt in through a link in the receipt or in the first update email.

## 2. Opt-in box on the Free Edition download form

The download must work whether or not the box is ticked. Do not make marketing consent a condition of the free download.

> Email: ________
> ☐ Yes, also email me tips, news and offers about Useful Agents for Founders, including the paid edition, from [Seller legal name], [address], [support email]. I can unsubscribe at any time.
> **Get the Free Edition** (button)
>
> We use your email to send the download link. See our Privacy Policy ([Privacy Policy URL]).

## 3. Confirmation email (double opt-in)

Send only to people who ticked an opt-in box. Add them to the marketing list only after they click the confirmation link.

> **Subject:** Please confirm your subscription
>
> Hi {first name},
>
> You asked to get tips, news and offers about Useful Agents for Founders from [Seller legal name].
>
> **Confirm my subscription** (button)
>
> If you didn't ask for this, ignore this email. We won't email you again.
>
> You can unsubscribe at any time, with the link at the bottom of every email.
>
> (Mandatory footer, section 4)

If your email tool doesn't know the first name, use just "Hi,".

Double opt-in isn't required by CASL, but it gives strong proof of consent and is good practice under the GDPR.

## 4. Mandatory footer for every commercial email

> You're receiving this email because you signed up for news about Useful Agents for Founders on {signup date}.
>
> [Seller legal name] (Useful Agents for Founders) · [address] · [support email] · [Website URL]
>
> Unsubscribe (link) · Privacy Policy (link to [Privacy Policy URL])

Rules for the footer:
- The **sender name** must identify you (and the business name you trade under, if different).
- The **mailing address** must be a real postal address where you receive mail. A PO box or mail-forwarding address that you check is a common alternative to a home address.
- Give at least one **contact method**: email, web form or phone.
- The **unsubscribe link** must work in one or two clicks, with no login and no fee.
- Process every unsubscribe **within 10 business days**. Most email tools do it instantly: turn that on.
- The contact details and unsubscribe link must keep working for **at least 60 days** after you send the email.

**Update notices and other emails that don't need consent:** put the same full footer on them, including the unsubscribe link. This is the safe choice: some of these messages are exempt from consent but still have to identify you and offer a way to unsubscribe. Receipts sent by the Reseller carry the Reseller's own footer.

## 5. Transactional vs commercial

| Email | Type | Consent needed? |
|---|---|---|
| Receipt and download link | Transactional (sent by the Reseller) | No |
| Free Edition download link | Transactional | No |
| 1.x update notice to buyers ("Version 1.0.2 is out, download here") | Transactional, if it contains only the update | No (use the full footer from section 4) |
| Support replies | Transactional | No |
| Update notice that also promotes version 2 or another product | Commercial | **Yes** |
| Launch announcements, newsletters, tips, offers | Commercial | **Yes** |
| Upgrade offer to Free Edition users | Commercial | **Yes** |

Keep transactional emails free of promotions. If you add an offer, the email becomes commercial and needs consent.

CASL also allows "implied consent" for a limited time after a purchase. This kit doesn't rely on it: use express opt-in only, which is simpler and also works for the GDPR.

## 6. Record-keeping

Under CASL, the sender must be able to prove consent. Keep, for each subscriber:
- email address;
- date and time of opt-in and of confirmation (double opt-in click);
- the form used (checkout, Free Edition form, other) and its URL;
- the exact opt-in text shown at that time (keep a dated copy of each version);
- the IP address, if your email tool logs it;
- the unsubscribe date, if any.

Keep consent records for 3 years after the person unsubscribes [default — change if needed], and keep a suppression list of unsubscribed emails so you never re-add them. Most email tools record all of this: export a copy every 3 months.

Do not buy, rent or import email lists. Do not add people who emailed you for support, or who bought before the opt-in box existed, unless they opt in.

## 7. Privacy Policy link

Every form and every email links to the Privacy Policy, which explains the email list (section 4 of the policy) and how to unsubscribe.
