class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        # Collapse n down to at most 3 bulbs (first 3 bits determine the full state)
        m = min(n, 3)
        full_mask = (1 << m) - 1

        # Basis vectors (bit 0 = bulb 1, bit 1 = bulb 2, bit 2 = bulb 3)
        # b1: all bulbs, b2: even (bulb 2), b3: odd (bulbs 1, 3), b4: 3k+1 (bulb 1)
        buttons = (
            full_mask,
            0b010 & full_mask,
            0b101 & full_mask,
            0b001 & full_mask,
        )

        # Enumerate all 2^4 = 16 parity combinations x in {0, 1}^4
        seen = set()
        for mask in range(16):
            used = mask.bit_count()
            if used <= presses and (presses - used) % 2 == 0:
                state = full_mask  # all bulbs start ON
                for i in range(4):
                    if (mask >> i) & 1:
                        state ^= buttons[i]
                seen.add(state)

        return len(seen)        