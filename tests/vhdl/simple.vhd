-- SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
-- SPDX-License-Identifier: Apache-2.0

library ieee;
    use ieee.std_logic_1164.all;
    use ieee.std_logic_arith.all;
    use ieee.std_logic_unsigned.all;
    use ieee.numeric_std.all;

entity simple is
    generic (
        g_width : integer := 8
    );
    port (
        i_clk : in std_logic;
        i_d   : in std_logic_vector(g_width-1 downto 0);
        o_d   : out std_logic_vector(g_width-1 downto 0)
    );
end entity simple;

architecture rtl of simple is

    signal s_temp : std_logic_vector(g_width-1 downto 0);

begin
    p: process(i_clk)
    begin
        if rising_edge(i_clk) then
            s_temp <= i_d + std_logic_vector(to_unsigned(1, g_width));  -- Adding 1 as a binary value (1 bit wide)
        end if;
    end process p;

    o_d <= s_temp;

end architecture rtl;
