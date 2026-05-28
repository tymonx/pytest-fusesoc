-- SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
-- SPDX-License-Identifier: Apache-2.0

library ieee;
    use ieee.std_logic_1164.all;
    use ieee.std_logic_arith.all;
    use ieee.std_logic_unsigned.all;
    use ieee.numeric_std.all;

use std.env.finish;

entity simple_tb is
    generic (
        g_width : integer := 8
    );
end entity simple_tb;

architecture tb of simple_tb is
    signal i_clk : std_logic := '0';
    signal i_d   : std_logic_vector(g_width-1 downto 0) := (others => '0');
    signal o_d   : std_logic_vector(g_width-1 downto 0);
begin
    i_clk <= not i_clk after 10 ns;

    dut: entity work.simple
        generic map (
            g_width => g_width
        )
        port map (
            i_clk => i_clk,
            i_d => i_d,
            o_d => o_d
        );

    test: process begin
        i_d <= std_logic_vector(to_unsigned(0, g_width));

        wait until rising_edge(i_clk);

        i_d <= std_logic_vector(to_unsigned(1, g_width));

        finish;
    end process test;
end architecture tb;
