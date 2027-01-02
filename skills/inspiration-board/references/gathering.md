# Gathering a library

How to collect a lot of good pictures, keep the best and make them easy to find again.

## Where to look

| Place | Good for | Watch out |
| --- | --- | --- |
| App Store and Google Play pages | Large pictures of real app screens | They're made to sell, so crop off the headline and the phone |
| Product websites | Type, layout, how something is explained | Take the picture before you scroll, and one after |
| Museums and public archives | Posters, charts, objects, often free to use | Check what each one says about rights before anyone uses a picture outside this private library |
| Mobbin or another library | Whole flows inside apps | Only if it's already connected and its terms allow it |
| Their own screenshots | Taste, and screens behind a sign-in | Leave out private details |

**From the App Store,** `https://itunes.apple.com/lookup?id=<number>` lists an app's large pictures.

- Get the number from the App Store link on the product's own website. Don't trust one from memory.
- Check that the name that comes back is the app you meant.
- For a bigger picture, change the size at the end of its address, such as `392x696bb`, to `1290x2796bb`.
- Wait a few seconds between searches. It refuses you if you go fast.

**For sparks,** go past posters. Try charts and maps, signs, tickets and forms, tools and toys, books and packaging, from more than one country and time. If all your sparks come from one place, keep looking.

Design award lists are a good way to find names. Search in plain words for the job, not the product: "tells you what to do next" finds a train app and a recipe.

**Stay polite.** Go slowly. If a site refuses you, even with only an error like 403, leave it. Never get around a security check, a sign-in, a paywall or a cookie box. Skip that site and look elsewhere. Never put the person's name, product or plans in a search or a request.

## Look before you keep

1. Put 40 to 60 small pictures on one sheet, and look at the sheet. It's much quicker than opening each one. `scripts/pictures.py` makes sheets and crops, and explains itself when you run it.
2. Mark the ones that do something great for people. "Gives one reason you can check" is great. "Clean and modern" is only fine. If you can't say what it does in one plain line, skip it.
3. Get the largest size of the ones you kept, and crop to the part that makes the point.
4. Put the crops on a sheet and look again. Fix any with half a headline, a cut-off word or a dark border.
5. Drop near copies. Two screens from one app should teach two different things.

Aim for mostly patterns, with about one spark for every three. 150 to 300 pictures is plenty for a product. Even 50 good ones is a useful start. If they ask for fewer, use fewer tags too.

## The format

`inspiration/library/library.jsonl` has one line for each picture. The pictures sit in `inspiration/library/img/`.

```json
{"id": "flight-delay", "img": "flight-delay.jpg", "kind": "pattern", "title": "Flight app: why you're late", "why": "Gives one reason you can check.", "tags": ["says why", "admits a guess"], "source": "Flight app", "url": "https://example.com/app", "saved": "2026-12-29", "by": "ai", "starred": false}
{"id": "safety-poster", "img": "safety-poster.jpg", "kind": "spark", "title": "Safety poster", "why": "Says exactly where the danger is.", "idea": "Say what happens if it goes wrong, right where it could.", "tags": ["says why"], "source": "City archive", "url": "https://example.com/poster", "saved": "2026-12-29", "by": "ai", "starred": false}
```

- `why` says what it does for people, not how it looks.
- `idea` is for sparks only. Write something you could try tomorrow.
- `tags` name what it's good at, starting with the moments that matter for this product. Use the same words each time, and about 15 in all. Patterns and sparks share them, so one search finds both.
- `by` is `ai` if you found it, or `them` if they did.
- `place` is `our industry`, `same feature` or `anywhere else`. Fill it in, because a board needs a mix. Competitive Review saves rivals' screens as `our industry`. A library from before this may not have it.

The file is made to be searched, not read. To find examples for a task, search it for a tag, read the matching lines, and open only the pictures that fit.

## Keep it private

These pictures belong to other people. Keep the folder in a private repo and never publish the page. If you can't tell whether the repo is private, ask before you save any.
