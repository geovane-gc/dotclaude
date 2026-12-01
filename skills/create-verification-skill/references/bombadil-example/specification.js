import { always } from "@antithesishq/bombadil";
import { actions, extract } from "@antithesishq/bombadil/terminal";

const count = extract((state) => {
    const match = /^count=(-?\d+)$/.exec(state.grid.rowText(0).trim());
    return match ? Number(match[1]) : null;
});

export const nonNegativeCount = always(
    () => count.current == null || count.current >= 0,
);

export const counterCommands = actions(() =>
    count.current == null
        ? []
        : [
              { TypeText: { Regexp: "up\n" } },
              { TypeText: { Regexp: "down\n" } },
          ],
);
