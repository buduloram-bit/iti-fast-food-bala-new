ITI FAST FOOD BALA — V23 TO V27 BEST FEATURES BUILD
Single website/PWA package. Files are kept directly in the ZIP root (no nested ZIPs or version folders).

FEATURES RETAINED FROM THE VERSIONS
- V23: Owner login persistence for multiple devices, owner dashboard, live orders, kitchen display, voice assistant, payment screenshot workflow and order controls.
- V24: Prime / Prime Plus membership requests, manual owner payment verification and activation, delivery/COD rules, monthly ranking tools, penalty and recipe sections.
- V25: Customer bill layout and MPrinter/Android print-dialog workflow.
- V26: Unified customer udhari account for online + offline credit, plus backup support.
- V27: Customer mobile-number username + password login (Email/Password provider; no SMS OTP), with the previous customer/owner/kitchen features retained.

IMPORTANT LIMITATIONS / SETUP
1. This is a website/PWA ZIP, not a signed Android APK or iOS IPA.
2. Back up the current GitHub repository before replacing files.
3. Enable Firebase Authentication Email/Password. Customer login uses a mobile-number-based username alias and password; it does not send SMS OTP.
4. In firestore.rules and storage.rules, replace PASTE_OWNER_AUTH_UID_HERE with the actual Owner Firebase Auth UID before publishing. Never publish the placeholder.
5. Review and publish the rules in Firebase Console. Back up existing rules before replacing them.
6. Firebase Storage must be enabled for payment screenshot and QR image uploads.
7. Membership payments are manually checked by the Owner; screenshot upload alone does not activate a membership.
8. Print workflow uses Android/browser print support and a paired printer/service. Direct silent Bluetooth ESC/POS printing is not guaranteed.
9. Voice recognition depends on browser support and microphone permission; keep the owner dashboard open in the foreground.
10. The included files have not been tested against the live Firebase project or a physical printer. Test login, order placement, owner actions, membership, credit ledger, kitchen, backup and printing with test accounts before going live.

PROJECT
Firebase project: iti-fast-food-bala
Customer page: https://buduloram-bit.github.io/iti-fast-food-bala/
Owner page: https://buduloram-bit.github.io/iti-fast-food-bala/owner.html
Kitchen page: https://buduloram-bit.github.io/iti-fast-food-bala/kitchen.html

This build uses the V27 customer page and the V26/V27 owner dashboard, rules and shared assets, since those later versions already contain the cumulative features from earlier versions.
