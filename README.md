# Aly & Doaa — our story

## Put it online (Vercel)
1. Go to vercel.com/drop, sign in (free), drag in aly-and-doaa-website.zip and press Deploy.

Other ways (unzip first):
- Install Node.js, open a terminal in the folder and run `npx vercel --prod`, accepting the defaults.
- Or upload the folder to a **private** GitHub repository and import it at vercel.com/new (framework: Vite).

Anyone with the link can see the photos, so share it only with Aly.

## Run on your laptop
`npm install` then `npm run dev`

## Edit
- All wording: `tools/html.py`, then `python3 tools/html.py` (or edit `index.html` directly)
- Photos: `public/images/` (keep the same file names)
- Song: `public/audio/our-song.mp3` (an original instrumental made for this site)
- Colours and layout: `src/style.css`
