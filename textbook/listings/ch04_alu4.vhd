library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;

entity alu4 is
    port ( A, B : in  std_logic_vector(3 downto 0);
           S    : in  std_logic_vector(2 downto 0);
           F    : out std_logic_vector(3 downto 0);
           Z, N, C, V : out std_logic );
end alu4;

architecture behavioral of alu4 is
    signal op2, R : std_logic_vector(3 downto 0);
    signal sum, k : unsigned(4 downto 0);
    signal arith  : std_logic;
begin
    -- one adder does ADD, SUB and INC
    arith <= '1' when S = "000" or S = "001"
                   or S = "111" else '0';
    op2   <= B     when S = "000" else
             not B when S = "001" else "0000";
    k     <= "00001" when S = "001" or S = "111"
             else "00000";            -- carry-in
    sum   <= resize(unsigned(A), 5)
           + resize(unsigned(op2), 5) + k;

    -- result multiplexer
    with S select R <=
        std_logic_vector(sum(3 downto 0))
                when "000" | "001" | "111",
        A and B when "010",
        A or B  when "011",
        A xor B when "100",
        not A   when "101",
        B       when others;

    -- outputs and flags
    F <= R;
    Z <= '1' when R = "0000" else '0';
    N <= R(3);
    C <= sum(4) and arith;
    V <= arith when A(3) = op2(3)
                and sum(3) /= A(3) else '0';
end behavioral;
