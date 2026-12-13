ITI FAST FOOD BALA — Fresh Rebuild

Files in this package:
- index.html: Customer ordering website
- owner.html: Owner dashboard (Firebase Gmail/password + authorized UID check)
- kitchen.html: Kitchen display, opened from Owner Dashboard
- food photos, app icons, manifest, service worker
- firestore.rules and storage.rules (reference copies; do not replace live rules unless reviewed)

Customer features retained: customer profile/session, menu, cart, checkout, pickup/delivery rules, UPI screenshot submission, My Orders, Prime/Prime Plus membership and monthly ranking.
Owner features retained: live orders, payment verification, customer accounts, menu availability, custom items/photos, delivery/shop controls, kitchen screen, billing/receipt, customer credit/udhari, stock, expenses, reports, membership approvals and ranking.

Firebase project: iti-fast-food-bala-new
Owner authorization: existing single authorized UID check retained in owner.html.

GitHub Pages upload: extract this ZIP and upload all files from this folder to the ROOT of the repository. Keep filenames and image files together. Enable GitHub Pages from the main branch / root.

Important: Firebase Authentication Email/Password provider and Firestore/Storage rules must already be configured in the Firebase project. A successful JavaScript syntax check does not prove live Firebase credentials or security rules.
