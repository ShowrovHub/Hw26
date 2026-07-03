#!/bin/bash

# কালার কোড (ঐচ্ছিক সাজসজ্জার জন্য)
GREEN='\033[0;32m'
CYAN='\033[0;36m'
YELLOW='\033[1;33m'
NC='\033[0m' # নো কালার

# প্রয়োজনীয় প্যাকেজ ইনস্টল চেক করা
echo -e "${CYAN}[*] Checking required packages...${NC}"
apt update -y && apt upgrade -y
apt install figlet lolcat -y

# টার্মিনাল ক্লিয়ার করা
clear

# ব্যানার ডিসপ্লে (এখানে YOUR_NAME এর জায়গায় আপনার নাম দিতে পারেন)
echo -e "${GREEN}===========================================${NC}"
figlet -f slant "WELCOME" | lolcat
figlet -f standard "SHOWROV" | lolcat
echo -e "${GREEN}===========================================${NC}"

# নিচের সাব-টেক্সট বা ইনফো
echo -e "${YELLOW}  [+] Created By : Your GitHub Username ${NC}"
echo -e "${YELLOW}  [+] GitHub     : github.com/your-username ${NC}"
echo -e "${CYAN}-------------------------------------------${NC}"
echo ""
