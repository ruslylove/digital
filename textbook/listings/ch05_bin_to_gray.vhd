library ieee;
use ieee.std_logic_1164.all;

entity bin_to_gray is
    port ( B : in  std_logic_vector(3 downto 0);
           G : out std_logic_vector(3 downto 0) );
end bin_to_gray;

architecture dataflow of bin_to_gray is
begin
    G(3) <= B(3);
    G(2) <= B(3) xor B(2);
    G(1) <= B(2) xor B(1);
    G(0) <= B(1) xor B(0);
end dataflow;
