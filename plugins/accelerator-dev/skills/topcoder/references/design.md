# Interface design

Design for the actual CLI, library, service, pipeline or UI. Follow existing names, layout, APIs and error handling. Prefer at most two nesting levels.

Give each screen, command or module one primary job. Use plain nouns and verb-object actions.
Cut decorative flags, options and motion. Avoid placeholders, fake data and premature success messages.
Errors should say what failed and what to do next.

Exercise the public interface end to end, including invalid inputs and failures.
For UI changes, check edge viewports, keyboard navigation and accessibility.
