# Launch Legal Checklist: Useful Agents for Founders

> Founder-only to-do. Decided 2026-11-26: no lawyer review (low-stakes USD 49 digital product). The documents are final apart from the placeholders in PLACEHOLDERS.md. Tick each box before the product page goes live.

## 1. Choose the Reseller (blocker)

Lemon Squeezy is closing, so pick another merchant of record. It must:

- [ ] act as merchant of record and collect sales tax on each sale;
- [ ] show a **required, unchecked terms checkbox** that links to your Licence, Product Terms and Privacy Policy;
- [ ] offer a **French checkout** (shown in French to Québec buyers);
- [ ] collect, for EU/UK buyers, **consent to immediate delivery and the acknowledgement** that the 14-day withdrawal right is lost once the download starts, repeat it in the receipt, and offer a way to withdraw online;
- [ ] deliver digital files (both `.plugin` files with each order), or support an add-on that does;
- [ ] allow an optional **custom marketing opt-in box** (nice to have: see EMAIL_CONSENT.md section 1).

Then:

- [ ] Read its Buyer Terms. If its refund practice or governing law is more generous to buyers than PRODUCT_TERMS sections 7 and 14, change our text to match. Never promise less than the Reseller actually does.
- [ ] Fill [Reseller name], [Reseller buyer terms URL] and [Reseller location] in every document.
- [ ] If you ever change Reseller again, email existing buyers how to keep getting 1.x updates (PRODUCT_TERMS section 5).

## 2. Business registration

- [ ] **Register "Useful Agents for Founders" with the Registraire des entreprises du Québec (REQ)** if you sell under that name rather than your own full name. Add the NEQ to the documents. If you sell under your own name only, delete [NEQ, if registered].
- [ ] **Name check:** search "Useful Agents for Founders" and "Entrepreneur" in the Canadian Trademarks Database and the USPTO search tool. "Entrepreneur" is a registered mark of a US magazine publisher. Keep "Plugin" in every use, never use their logo or styling, and keep the name change option open (see residual risks).
- [ ] **Taxes:** check with Revenu Québec's online guidance (or an accountant, if you already have one) whether you must register for GST/QST yourself, and how to report the Reseller's payouts as income.

## 3. Checkout and receipt settings

- [ ] Terms checkbox, unchecked, required to pay:
  > ☐ I have read and accept the Single-User Licence, the Product Terms and the Privacy Policy.
  Make each document name a link to its full published text. French checkout: « J'ai lu et j'accepte la Licence d'utilisateur unique, les Conditions du produit et la Politique de confidentialité. »
- [ ] If the Reseller has no built-in EU/UK step, add a second required checkbox:
  > ☐ I agree to get the download right away, and I understand that I lose my 14-day right of withdrawal once the download starts.
  French checkout: « Je consens à recevoir le téléchargement immédiatement et je comprends que je perds mon droit de rétractation de 14 jours dès le début du téléchargement. »
- [ ] Marketing opt-in box (EMAIL_CONSENT.md section 1), if supported. Otherwise skip it.
- [ ] Product page or checkout shows, before payment: your legal name and address, support email, a description of the Plugin and what it needs, the total price and currency, taxes, delivery method, and the refund policy.
- [ ] Receipt email includes the download link, the licence name, links to the documents and, for EU/UK buyers, the withdrawal acknowledgement.

## 4. Website and domain

- [ ] Buy a **custom domain** and point the website and download pages to it.
- [ ] Set up a **branded support email** on that domain (for example support@ and privacy@, or one address for both) and use it for [support email] and [privacy email].
- [ ] Publish the **Licence, Free Edition Licence, Product Terms, Privacy Policy and Notices** on the site, each at a fixed URL, in French and English. Show the French version first, or side by side, for Québec visitors.
- [ ] Keep a dated copy of each published version at [Past versions URL].
- [ ] Footer links on every page: Licence · Product Terms · Privacy · Notices · Contact · Français/English.
- [ ] **Cookies:** keep the site free of analytics and ad pixels (Privacy Policy section 11, default). If you add any later, first switch to the "analytics" wording in PLACEHOLDERS.md, add a banner with tracking off by default, and list the provider in Privacy Policy section 6.

## 5. Package the documents

- [ ] Add `LICENSE.txt` and `NOTICES.md` (English edition) and `LICENCE.txt` and `AVIS_DE_TIERS.md` (French edition) to the paid `.plugin` files.
- [ ] Add `FREE_EDITION_LICENSE.txt`/`LICENCE_EDITION_GRATUITE.txt` and the notices file to each Free Edition `.plugin` file.
- [ ] Replace `dist/LICENSE.txt` with the new version, and delete `docs/TERMS_OF_SALE.md` (replaced by PRODUCT_TERMS.md).
- [ ] Keep the BMC credit line in the chart code ("Business Model Canvas by Strategyzer.com (CC BY-SA 3.0)").

## 6. Privacy (Law 25)

- [ ] **Person in charge:** write and keep a one-line dated note naming yourself person in charge of the protection of personal information. Publish your title and contact details (Privacy Policy section 2 does this).
- [ ] **Transfer assessment** for each provider that stores data outside Québec (Reseller, email tool, host, business email): one short page each covering what data, why, the provider's security and contract terms, and the destination country's privacy law. Keep them on file. Privacy Policy section 7 says these exist, so do them before launch.
- [ ] Accept each provider's data processing terms and save a copy (Privacy Policy section 6 says these exist).
- [ ] Start a **confidentiality incident register** (spreadsheet: date, what happened, data involved, people affected, risk of serious injury yes/no, notices sent).
- [ ] Write a short note on how you answer access, correction and deletion requests within 30 days.
- [ ] Set the retention periods in your tools to match Privacy Policy section 8 (calendar reminders are enough).
- [ ] Turn on two-factor authentication on the Reseller, email tool, host and business email accounts.

## 7. Email (CASL)

- [ ] Choose the email service provider and fill [Email service provider] and its location.
- [ ] Set up the opt-in boxes, double opt-in and footer from EMAIL_CONSENT.md, in French and English.
- [ ] Choose the mailing address for the footer (a PO box or mail-forwarding address is fine if you check it).
- [ ] Turn on instant unsubscribe.
- [ ] Confirm the tool keeps consent records; set a reminder to export them every 3 months.

## 8. Fill and publish

- [ ] Fill every placeholder with PLACEHOLDERS.md, in both languages, in one pass.
- [ ] Review each "[default — change if needed]" / "[par défaut — à modifier au besoin]" value, keep or change it, then delete the marker.
- [ ] Run the check at the end of PLACEHOLDERS.md to confirm no placeholder or default marker is left, then set the effective date and publish.

## Residual risks (accepted, no lawyer)

- **Consumer-law limits:** the "as is" and liability-cap wording may not hold against Québec, EU or UK consumers. The documents already say so and give way to the law, so the likely cost is a refund or a small claim, not an invalid contract.
- **French-first rule:** Québec's language law expects French contract terms to be offered first. This depends on the Reseller's checkout and your site showing French first or side by side.
- **Name conflict:** "Entrepreneur" is a registered mark that its owner is known to enforce. No professional clearance search was done; a demand letter could force a rename.
- **Statements that depend on you:** the Privacy Policy says transfer assessments and provider agreements exist, and the Product Terms promise support times. Doing those tasks is what makes the statements true.
- **Reseller unknown:** its Buyer Terms (refunds, governing law, checkout consent) are not yet checked against ours; section 1 of this checklist covers this.
