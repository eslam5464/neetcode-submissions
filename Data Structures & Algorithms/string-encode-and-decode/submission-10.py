class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for str_entry in strs:
            encoded_str+= f"{str_entry}#{str(len(str_entry)).zfill(3)}"

        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_list = []
        current_str = ""
        count = 0

        while count< len(s):
            current_letter = s[count]

            if count +3 <= len(s):
                valid_split = s[count+1].isnumeric() and s[count+2].isnumeric() and s[count+3].isnumeric()
            else:
                valid_split = False

            if current_letter == "#" and valid_split:
                count+=3
                decoded_list.append(current_str)
                current_str=""
            else:
                current_str += current_letter
            
            count+=1
            
        return decoded_list