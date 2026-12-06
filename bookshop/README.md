# Shop website: Vintage, Old, Cool

A simple website for selling curiosities, militaria, books and prints, homewares and ephemera, with no monthly fee, no database and no
programming needed. It is three files:

| File | What it is |
|---|---|
| `index.html` | The public website: the books drawn as a shelf, a searchable catalog, a page for each book with photos, edition, condition and price, plus how to buy, shipping and returns. |
| `catalog.js` | The shop's details and the list of books. The website reads it. |
| `admin.html` | The **catalog editor**, for the owner only. Add books, drop in photos, research prices, then download a new `catalog.js`. |

`PRICING-GUIDE.md` explains how to identify, grade and price each book.

## Everyday use

1. Open `admin.html` in Chrome, Edge, Safari or Firefox (double-click it).
2. On **Shop details**, put in the shop name, email, phone and policies.
3. On **Books**, delete the sample books and choose **+ Add a book** for each of yours. Fill in what you
   know, add photos (they are shrunk automatically), and use **Price research** to look up and record
   comparable sales. Costs, research and notes stay private: they never go on the website.
4. Choose **Download catalog.js** and put it in the website folder, replacing the old one.
5. Upload the new `catalog.js` to the host (below). The site updates within a minute.

The editor keeps your work in the browser between visits, but **choose "Download private backup" after
each session** and keep the file somewhere safe (it holds your costs and research too). **Open backup…**
loads it on another computer. **Download spreadsheet (CSV)** gives an inventory you can open in Excel.

Mark a book **on hold** when someone has asked for it and **sold** once paid: sold books drop off the
catalog (visitors can still choose "Everything, including sold"). Each book has its own link, such as
`yoursite.com/#orchard-road-first`, to share in emails and on social media.

Photos are stored inside `catalog.js`, which keeps things simple for a catalog of up to about 150 books.
For a bigger catalog, put photo files in an `images/` folder and list them on a book as
`"photos": ["images/orchard-road-1.jpg"]` in `catalog.js`.

## Selling militaria

Payment services and marketplaces have rules on militaria. Stripe, PayPal and Square restrict weapons
(including many blades and deactivated firearms) and ammunition, and eBay bans most items bearing Nazi
symbols. Read the current rules of the payment service before making a payment link for such a piece; for
restricted items use "Ask about this" and arrange payment in a way the law and the service allow.

## Taking payment

The simplest way is a **payment link** for each book, which needs no shopping cart:

- **Stripe** (stripe.com → Payment Links), **PayPal** (paypal.com → Pay Links and Buttons) or
  **Square** (Square Online Checkout → payment links). Each charges about 3% per sale and nothing monthly.
- Make a link for the book's price (set the quantity to 1 and turn on "collect shipping address"),
  paste it into the book's **Payment link** box, and the book shows a **Buy now** button.
- Without a link, the book shows **Ask about this book**, which opens an email to the shop. That suits
  expensive books, where buyers usually want to ask questions first.

When a book sells, set it to **sold** right away and deactivate its payment link so it can't be bought twice.

## Putting it online (free)

Any host for plain web pages works. Upload the **whole folder except `admin.html`**: the editor works on
your own computer and shouldn't be public. Two easy options:

- **Netlify Drop:** go to app.netlify.com/drop, make a free account, and drag the folder onto the page.
  To update, drag the folder again (or just the new `catalog.js` under **Deploys**).
- **GitHub Pages:** put the files in a GitHub repository, then Settings → Pages → deploy from the branch.

Both give a free web address; a custom one (such as `backshelfbooks.com`, about $12 a year from any
domain registrar) can be connected in their settings.

## When to use something else

If the shop grows to hundreds of listings, needs a cart for buying several books at once, or wants
automatic stock and tax handling, a hosted shop (Shopify, Square Online, Big Cartel) or a bookseller
marketplace (AbeBooks, Biblio, eBay) is the better fit. Many book dealers list on a marketplace for reach
and keep a website like this one as their own catalog, with lower fees for repeat buyers.
