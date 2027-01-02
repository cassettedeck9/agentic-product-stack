# Saving the best screens for inspiration

You look closely at every competitor's product once, here. Keep the few screens worth learning from, so nobody has to go looking for them again. Inspiration Board starts with them and spends its time on great work from everywhere else.

They go in the product's **library**, `inspiration/library/`, beside `competitive.md`. A **board** is different: it holds the few examples picked for one piece of work, and nothing goes on one until the person picks it.

## What earns a place

- **It does something great for people,** and you can say what in one plain line. "Shows one reason you can check" is great. "Clean and modern" isn't.
- **Up to two for each competitor,** and about ten in all. One from "Also in this market" can count too, if you've opened its page. None is a fine answer. Being the market leader doesn't earn a place, and neither does being the best of a weak bunch.
- **Each one teaches something different.** If two competitors do the same thing well, keep the clearer one.
- **It fits what the product has ruled out.** If a great screen has something in it that `decisions.md` says no to, such as a streak, save it only for its other idea, and say which part to leave.

`competitors/screens/` is the evidence: what each product looks like, good and bad. Most of those pictures don't belong in the library.

## Save them

Do this once, after every profile is done and you've looked at all the pictures. If helpers wrote the profiles, they can suggest screens, but you choose and save them.

1. Crop each one to the part that makes the point, and save it in `inspiration/library/img/`. Leave the original in `competitors/screens/`.
2. Add one line for each to `inspiration/library/library.jsonl`. Make the file if there isn't one.

   ```json
   {"id": "crumbline-pickup-door", "img": "crumbline-pickup-door.jpg", "kind": "pattern", "title": "Crumbline: which door to use", "why": "Shows a photo of the right door, so you don't have to look for it.", "tags": ["picking up"], "source": "Crumbline", "url": "https://crumbline.example/app", "place": "our industry", "saved": "2026-12-29", "by": "ai", "starred": false}
   ```

   - `why` says what it does for people. It's your reading until the person agrees.
   - `tags` are the moments from your walkthrough, in the same few words each time. If the library already has tags, use those first.
   - `saved` is the day the picture was taken, which is the date in the profile.
   - `place` is always `our industry`. That's how Inspiration Board knows the competitors are covered.
   - `starred` is always `false`. Only the person stars.
3. List them in `competitive.md` under "Visual inspiration", one line each, marked as waiting for their pick.
4. If the Inspiration Board skill is installed, run its `scripts/library_page.py` on the library folder. It checks every line and makes a page they can browse. If it isn't, the files are enough, and that skill will find them.

Say it in one line when you show the review: how many you saved, where, and that they'll choose from them when they get to inspiration. Don't ask them to choose now. The review already has a question for them.

## When there's already a library

- **Add, never overwrite.** Leave every line that's there, above all a star or a reason in the person's words.
- **Skip what's already in it,** and anything under "Turned down" on a board in `inspiration/`.
- **When a screen changes,** save the new one as its own line. Remove an old one only if it isn't starred, no board uses it and nobody but you wrote it.

## Keep them private

They belong to other companies, so the same rule holds as for every screenshot here: a private repo only. If you can't tell whether it's private, don't save the pictures. Put links under "Visual inspiration" instead, with what makes each one great, and ask.
