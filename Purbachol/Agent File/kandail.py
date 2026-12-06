# Two lists (arrays) of items
agents = [ '1. Nazrul (Akhaliya)',
        '2. Kajal',
        '3. Mehedi',
        '4. Sikdar',
        '5. Golam Rasul',
        '6. Sorat Ali',
        '7. Mamun',
        '8. Sorowardi',
        '9. Anar member',
        '10. Shorif member',
        '11. Noor Alam',
        '12. Juwal Member',
        '13. Faruk Member',
        '14. Jahidul Islam',
        '15. Nazrul Gutuliya',
        '16. Ponir Mia',
        '17. Rofiq Mia',
        '18. Kobir Hossen',
        '19. Arif Member',
        '20. Akter Momin',
        '21. Lal Miya',
        '22. Shohel Miya',
        '23. Kamrul Islam (Kornel)',
        '24. Fozlul Hoq',
        '25. Sadiqur Rahman (gutuliya)',
        '26. Korsed Alam',
        '27. Razib hossen Dulal',
        '28. Sagir Ahmed (Babu)',
        '29. Rased Sorkar',
        '30. Monir Hossen',
        '31. Mohiuddin',
        '32. Azizul Haq',
        '33. Faysal',
        '34. Shopon Miya',
        '35. Sekh Abdul gaffar',
        '36. Robiul',
        '37. Nayan Parvaz',
        '38. Amir Hossain Bhuyain',
        '39. Gopal Da',
        '40. Mamun (Danga)',
        '41. Abdul Salam',
        '42. Sakil',
        '43. Mojammel Hoq',
        '44. Milton',
        '45. Aynal (Akhaliya)',
        '46. Aynul (Kandail)',
        '47. Mithu Chairman',
        '48. Jwel Mahmud',
        '49. Ripon Chairman',
        '50. Raju Prodan',
        '51. Ripon Membar',
        '52. Monzur / Sumon',
        '53. Zakaria',
        '54. Razib (Pubergao)',
        '55. Parvez',
        '56. Sahinur',
        '57. Moshiur Rahman Manik',
        '58. Mohin',
        '59. Fayez',
        '60. Sofiq',
        '61. Jahangir',
        '62. Akter',
        '63. Fazlu Mia',
        '64. Habibur rahman',
        '65. Khokon',
        '66. Masud Mia',
        '67. Nayon Mia',
        '68. Owners / Others Media',
        '69. Mosarof',
        '70. Saiful',
        '71. Sanower Hossen',
        '72. Ripon Master (Gutuliya)',
        '73. Arju Mia',
        '74. Shamim',
        '75. Siddiq Hajir Vai Masud',
        '76. Md. Rajib Molla',
        '77. Shopon Vuiya',
        '78. Mofiz Sir',
        '79. Johir (Sonpara)',
        '80. Mohammad Nasir Bokul',
        '81. Mhabubur Rahman',
        '82. Apel',
        '83. Momen Vuiya',
        '84. Abdur Rajjak',
        '85. Mr. Karim',
        '86. Md. Alauddin Molla',
        '87. Imam / Nihat',
        '88. Badol Mia',
        '89. Robiullah Hazi',
        '90. Md. Delower Hossen',
        '91. Selim',
        '92. Harun',
        '93. Melbrone Proropertiz Limited',
        '94. Kawsar ( Gutuliya)',
        '95. Abdus Sobahan',
        '96. Morshed / Nuru Member',
        '97. Jakir Bhuiyan / Amir',
        '98. Rasel / Lutfur rahman',
        '99. Zaman/ Samad(New)',
        '100. Almas Mia / Monir Member',
        '101. Awlad/Sojib Hossen',
        '102. Nihar / Suruj Ali']

cols = ["E6:E", "F6:F", "G6:G", "J6:J"]

# Loop 102 times
for i in range(102):
    test = (f'{agents[i]}\n')
    formula = (
        f'=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, '
        f'FILTER(Formulapage!{cols[0]}, Formulapage!B6:B="{agents[i]}", Formulapage!I6:I=id)), "")))'
        f'\t'
        f'=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, '
        f'FILTER(Formulapage!{cols[1]}, Formulapage!B6:B="{agents[i]}", Formulapage!I6:I=id)), "")))'
        f'\t'
        f'=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, '
        f'FILTER(Formulapage!{cols[2]}, Formulapage!B6:B="{agents[i]}", Formulapage!I6:I=id)), "")))'
        f'\t'
        f'=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum('
        f'FILTER(Formulapage!{cols[3]}, Formulapage!B6:B="{agents[i]}", Formulapage!I6:I=id)), "")))'
    )
    print(test, formula, end="\n\n")
print()

# 1. Nazrul (Akhaliya)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="1. Nazrul (Akhaliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="1. Nazrul (Akhaliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="1. Nazrul (Akhaliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="1. Nazrul (Akhaliya)", Formulapage!I6:I=id)), "")))

# 2. Kajal
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="2. Kajal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="2. Kajal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="2. Kajal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="2. Kajal", Formulapage!I6:I=id)), "")))

# 3. Mehedi
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="3. Mehedi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="3. Mehedi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="3. Mehedi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="3. Mehedi", Formulapage!I6:I=id)), "")))

# 4. Sikdar
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="4. Sikdar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="4. Sikdar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="4. Sikdar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="4. Sikdar", Formulapage!I6:I=id)), "")))

# 5. Golam Rasul
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="5. Golam Rasul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="5. Golam Rasul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="5. Golam Rasul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="5. Golam Rasul", Formulapage!I6:I=id)), "")))

# 6. Sorat Ali
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="6. Sorat Ali", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="6. Sorat Ali", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="6. Sorat Ali", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="6. Sorat Ali", Formulapage!I6:I=id)), "")))

# 7. Mamun
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="7. Mamun", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="7. Mamun", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="7. Mamun", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="7. Mamun", Formulapage!I6:I=id)), "")))

# 8. Sorowardi
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="8. Sorowardi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="8. Sorowardi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="8. Sorowardi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="8. Sorowardi", Formulapage!I6:I=id)), "")))

# 9. Anar member
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="9. Anar member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="9. Anar member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="9. Anar member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="9. Anar member", Formulapage!I6:I=id)), "")))

# 10. Shorif member
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="10. Shorif member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="10. Shorif member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="10. Shorif member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="10. Shorif member", Formulapage!I6:I=id)), "")))

# 11. Noor Alam
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="11. Noor Alam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="11. Noor Alam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="11. Noor Alam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="11. Noor Alam", Formulapage!I6:I=id)), "")))

# 12. Juwal Member
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="12. Juwal Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="12. Juwal Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="12. Juwal Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="12. Juwal Member", Formulapage!I6:I=id)), "")))

# 13. Faruk Member
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="13. Faruk Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="13. Faruk Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="13. Faruk Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="13. Faruk Member", Formulapage!I6:I=id)), "")))

# 14. Jahidul Islam
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="14. Jahidul Islam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="14. Jahidul Islam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="14. Jahidul Islam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="14. Jahidul Islam", Formulapage!I6:I=id)), "")))

# 15. Nazrul Gutuliya
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="15. Nazrul Gutuliya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="15. Nazrul Gutuliya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="15. Nazrul Gutuliya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="15. Nazrul Gutuliya", Formulapage!I6:I=id)), "")))

# 16. Ponir Mia
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="16. Ponir Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="16. Ponir Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="16. Ponir Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="16. Ponir Mia", Formulapage!I6:I=id)), "")))

# 17. Rofiq Mia
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="17. Rofiq Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="17. Rofiq Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="17. Rofiq Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="17. Rofiq Mia", Formulapage!I6:I=id)), "")))

# 18. Kobir Hossen
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="18. Kobir Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="18. Kobir Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="18. Kobir Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="18. Kobir Hossen", Formulapage!I6:I=id)), "")))

# 19. Arif Member
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="19. Arif Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="19. Arif Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="19. Arif Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="19. Arif Member", Formulapage!I6:I=id)), "")))

# 20. Akter Momin
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="20. Akter Momin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="20. Akter Momin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="20. Akter Momin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="20. Akter Momin", Formulapage!I6:I=id)), "")))

# 21. Lal Miya
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="21. Lal Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="21. Lal Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="21. Lal Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="21. Lal Miya", Formulapage!I6:I=id)), "")))

# 22. Shohel Miya
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="22. Shohel Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="22. Shohel Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="22. Shohel Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="22. Shohel Miya", Formulapage!I6:I=id)), "")))

# 23. Kamrul Islam (Kornel)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="23. Kamrul Islam (Kornel)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="23. Kamrul Islam (Kornel)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="23. Kamrul Islam (Kornel)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="23. Kamrul Islam (Kornel)", Formulapage!I6:I=id)), "")))

# 24. Fozlul Hoq
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="24. Fozlul Hoq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="24. Fozlul Hoq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="24. Fozlul Hoq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="24. Fozlul Hoq", Formulapage!I6:I=id)), "")))

# 25. Sadiqur Rahman (gutuliya)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="25. Sadiqur Rahman (gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="25. Sadiqur Rahman (gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="25. Sadiqur Rahman (gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="25. Sadiqur Rahman (gutuliya)", Formulapage!I6:I=id)), "")))

# 26. Korsed Alam
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="26. Korsed Alam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="26. Korsed Alam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="26. Korsed Alam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="26. Korsed Alam", Formulapage!I6:I=id)), "")))

# 27. Razib hossen Dulal
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="27. Razib hossen Dulal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="27. Razib hossen Dulal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="27. Razib hossen Dulal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="27. Razib hossen Dulal", Formulapage!I6:I=id)), "")))

# 28. Sagir Ahmed (Babu)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="28. Sagir Ahmed (Babu)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="28. Sagir Ahmed (Babu)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="28. Sagir Ahmed (Babu)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="28. Sagir Ahmed (Babu)", Formulapage!I6:I=id)), "")))

# 29. Rased Sorkar
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="29. Rased Sorkar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="29. Rased Sorkar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="29. Rased Sorkar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="29. Rased Sorkar", Formulapage!I6:I=id)), "")))

# 30. Monir Hossen
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="30. Monir Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="30. Monir Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="30. Monir Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="30. Monir Hossen", Formulapage!I6:I=id)), "")))

# 31. Mohiuddin
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="31. Mohiuddin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="31. Mohiuddin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="31. Mohiuddin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="31. Mohiuddin", Formulapage!I6:I=id)), "")))

# 32. Azizul Haq
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="32. Azizul Haq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="32. Azizul Haq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="32. Azizul Haq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="32. Azizul Haq", Formulapage!I6:I=id)), "")))

# 33. Faysal
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="33. Faysal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="33. Faysal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="33. Faysal", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="33. Faysal", Formulapage!I6:I=id)), "")))

# 34. Shopon Miya
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="34. Shopon Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="34. Shopon Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="34. Shopon Miya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="34. Shopon Miya", Formulapage!I6:I=id)), "")))

# 35. Sekh Abdul gaffar
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="35. Sekh Abdul gaffar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="35. Sekh Abdul gaffar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="35. Sekh Abdul gaffar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="35. Sekh Abdul gaffar", Formulapage!I6:I=id)), "")))

# 36. Robiul
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="36. Robiul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="36. Robiul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="36. Robiul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="36. Robiul", Formulapage!I6:I=id)), "")))

# 37. Nayan Parvaz
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="37. Nayan Parvaz", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="37. Nayan Parvaz", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="37. Nayan Parvaz", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="37. Nayan Parvaz", Formulapage!I6:I=id)), "")))

# 38. Amir Hossain Bhuyain
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="38. Amir Hossain Bhuyain", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="38. Amir Hossain Bhuyain", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="38. Amir Hossain Bhuyain", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="38. Amir Hossain Bhuyain", Formulapage!I6:I=id)), "")))

# 39. Gopal Da
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="39. Gopal Da", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="39. Gopal Da", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="39. Gopal Da", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="39. Gopal Da", Formulapage!I6:I=id)), "")))

# 40. Mamun (Danga)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="40. Mamun (Danga)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="40. Mamun (Danga)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="40. Mamun (Danga)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="40. Mamun (Danga)", Formulapage!I6:I=id)), "")))

# 41. Abdul Salam
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="41. Abdul Salam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="41. Abdul Salam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="41. Abdul Salam", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="41. Abdul Salam", Formulapage!I6:I=id)), "")))

# 42. Sakil
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="42. Sakil", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="42. Sakil", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="42. Sakil", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="42. Sakil", Formulapage!I6:I=id)), "")))

# 43. Mojammel Hoq
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="43. Mojammel Hoq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="43. Mojammel Hoq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="43. Mojammel Hoq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="43. Mojammel Hoq", Formulapage!I6:I=id)), "")))

# 44. Milton
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="44. Milton", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="44. Milton", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="44. Milton", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="44. Milton", Formulapage!I6:I=id)), "")))

# 45. Aynal (Akhaliya)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="45. Aynal (Akhaliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="45. Aynal (Akhaliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="45. Aynal (Akhaliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="45. Aynal (Akhaliya)", Formulapage!I6:I=id)), "")))

# 46. Aynul (Kandail)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="46. Aynul (Kandail)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="46. Aynul (Kandail)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="46. Aynul (Kandail)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="46. Aynul (Kandail)", Formulapage!I6:I=id)), "")))

# 47. Mithu Chairman
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="47. Mithu Chairman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="47. Mithu Chairman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="47. Mithu Chairman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="47. Mithu Chairman", Formulapage!I6:I=id)), "")))

# 48. Jwel Mahmud
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="48. Jwel Mahmud", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="48. Jwel Mahmud", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="48. Jwel Mahmud", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="48. Jwel Mahmud", Formulapage!I6:I=id)), "")))

# 49. Ripon Chairman
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="49. Ripon Chairman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="49. Ripon Chairman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="49. Ripon Chairman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="49. Ripon Chairman", Formulapage!I6:I=id)), "")))

# 50. Raju Prodan
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="50. Raju Prodan", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="50. Raju Prodan", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="50. Raju Prodan", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="50. Raju Prodan", Formulapage!I6:I=id)), "")))

# 51. Ripon Membar
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="51. Ripon Membar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="51. Ripon Membar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="51. Ripon Membar", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="51. Ripon Membar", Formulapage!I6:I=id)), "")))

# 52. Monzur / Sumon
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="52. Monzur / Sumon", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="52. Monzur / Sumon", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="52. Monzur / Sumon", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="52. Monzur / Sumon", Formulapage!I6:I=id)), "")))

# 53. Zakaria
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="53. Zakaria", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="53. Zakaria", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="53. Zakaria", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="53. Zakaria", Formulapage!I6:I=id)), "")))

# 54. Razib (Pubergao)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="54. Razib (Pubergao)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="54. Razib (Pubergao)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="54. Razib (Pubergao)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="54. Razib (Pubergao)", Formulapage!I6:I=id)), "")))

# 55. Parvez
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="55. Parvez", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="55. Parvez", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="55. Parvez", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="55. Parvez", Formulapage!I6:I=id)), "")))

# 56. Sahinur
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="56. Sahinur", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="56. Sahinur", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="56. Sahinur", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="56. Sahinur", Formulapage!I6:I=id)), "")))

# 57. Moshiur Rahman Manik
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="57. Moshiur Rahman Manik", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="57. Moshiur Rahman Manik", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="57. Moshiur Rahman Manik", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="57. Moshiur Rahman Manik", Formulapage!I6:I=id)), "")))

# 58. Mohin
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="58. Mohin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="58. Mohin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="58. Mohin", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="58. Mohin", Formulapage!I6:I=id)), "")))

# 59. Fayez
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="59. Fayez", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="59. Fayez", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="59. Fayez", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="59. Fayez", Formulapage!I6:I=id)), "")))

# 60. Sofiq
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="60. Sofiq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="60. Sofiq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="60. Sofiq", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="60. Sofiq", Formulapage!I6:I=id)), "")))

# 61. Jahangir
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="61. Jahangir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="61. Jahangir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="61. Jahangir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="61. Jahangir", Formulapage!I6:I=id)), "")))

# 62. Akter
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="62. Akter", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="62. Akter", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="62. Akter", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="62. Akter", Formulapage!I6:I=id)), "")))

# 63. Fazlu Mia
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="63. Fazlu Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="63. Fazlu Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="63. Fazlu Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="63. Fazlu Mia", Formulapage!I6:I=id)), "")))

# 64. Habibur rahman
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="64. Habibur rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="64. Habibur rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="64. Habibur rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="64. Habibur rahman", Formulapage!I6:I=id)), "")))

# 65. Khokon
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="65. Khokon", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="65. Khokon", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="65. Khokon", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="65. Khokon", Formulapage!I6:I=id)), "")))

# 66. Masud Mia
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="66. Masud Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="66. Masud Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="66. Masud Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="66. Masud Mia", Formulapage!I6:I=id)), "")))

# 67. Nayon Mia
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="67. Nayon Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="67. Nayon Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="67. Nayon Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="67. Nayon Mia", Formulapage!I6:I=id)), "")))

# 68. Owners / Others Media
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="68. Owners / Others Media", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="68. Owners / Others Media", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="68. Owners / Others Media", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="68. Owners / Others Media", Formulapage!I6:I=id)), "")))

# 69. Mosarof
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="69. Mosarof", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="69. Mosarof", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="69. Mosarof", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="69. Mosarof", Formulapage!I6:I=id)), "")))

# 70. Saiful
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="70. Saiful", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="70. Saiful", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="70. Saiful", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="70. Saiful", Formulapage!I6:I=id)), "")))

# 71. Sanower Hossen
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="71. Sanower Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="71. Sanower Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="71. Sanower Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="71. Sanower Hossen", Formulapage!I6:I=id)), "")))

# 72. Ripon Master (Gutuliya)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="72. Ripon Master (Gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="72. Ripon Master (Gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="72. Ripon Master (Gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="72. Ripon Master (Gutuliya)", Formulapage!I6:I=id)), "")))

# 73. Arju Mia
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="73. Arju Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="73. Arju Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="73. Arju Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="73. Arju Mia", Formulapage!I6:I=id)), "")))

# 74. Shamim
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="74. Shamim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="74. Shamim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="74. Shamim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="74. Shamim", Formulapage!I6:I=id)), "")))

# 75. Siddiq Hajir Vai Masud
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="75. Siddiq Hajir Vai Masud", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="75. Siddiq Hajir Vai Masud", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="75. Siddiq Hajir Vai Masud", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="75. Siddiq Hajir Vai Masud", Formulapage!I6:I=id)), "")))

# 76. Md. Rajib Molla
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="76. Md. Rajib Molla", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="76. Md. Rajib Molla", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="76. Md. Rajib Molla", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="76. Md. Rajib Molla", Formulapage!I6:I=id)), "")))

# 77. Shopon Vuiya
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="77. Shopon Vuiya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="77. Shopon Vuiya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="77. Shopon Vuiya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="77. Shopon Vuiya", Formulapage!I6:I=id)), "")))

# 78. Mofiz Sir
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="78. Mofiz Sir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="78. Mofiz Sir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="78. Mofiz Sir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="78. Mofiz Sir", Formulapage!I6:I=id)), "")))

# 79. Johir (Sonpara)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="79. Johir (Sonpara)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="79. Johir (Sonpara)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="79. Johir (Sonpara)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="79. Johir (Sonpara)", Formulapage!I6:I=id)), "")))

# 80. Mohammad Nasir Bokul
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="80. Mohammad Nasir Bokul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="80. Mohammad Nasir Bokul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="80. Mohammad Nasir Bokul", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="80. Mohammad Nasir Bokul", Formulapage!I6:I=id)), "")))

# 81. Mhabubur Rahman
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="81. Mhabubur Rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="81. Mhabubur Rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="81. Mhabubur Rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="81. Mhabubur Rahman", Formulapage!I6:I=id)), "")))

# 82. Apel
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="82. Apel", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="82. Apel", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="82. Apel", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="82. Apel", Formulapage!I6:I=id)), "")))

# 83. Momen Vuiya
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="83. Momen Vuiya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="83. Momen Vuiya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="83. Momen Vuiya", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="83. Momen Vuiya", Formulapage!I6:I=id)), "")))

# 84. Abdur Rajjak
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="84. Abdur Rajjak", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="84. Abdur Rajjak", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="84. Abdur Rajjak", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="84. Abdur Rajjak", Formulapage!I6:I=id)), "")))

# 85. Mr. Karim
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="85. Mr. Karim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="85. Mr. Karim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="85. Mr. Karim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="85. Mr. Karim", Formulapage!I6:I=id)), "")))

# 86. Md. Alauddin Molla
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="86. Md. Alauddin Molla", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="86. Md. Alauddin Molla", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="86. Md. Alauddin Molla", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="86. Md. Alauddin Molla", Formulapage!I6:I=id)), "")))

# 87. Imam / Nihat
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="87. Imam / Nihat", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="87. Imam / Nihat", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="87. Imam / Nihat", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="87. Imam / Nihat", Formulapage!I6:I=id)), "")))

# 88. Badol Mia
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="88. Badol Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="88. Badol Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="88. Badol Mia", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="88. Badol Mia", Formulapage!I6:I=id)), "")))

# 89. Robiullah Hazi
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="89. Robiullah Hazi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="89. Robiullah Hazi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="89. Robiullah Hazi", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="89. Robiullah Hazi", Formulapage!I6:I=id)), "")))

# 90. Md. Delower Hossen
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="90. Md. Delower Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="90. Md. Delower Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="90. Md. Delower Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="90. Md. Delower Hossen", Formulapage!I6:I=id)), "")))

# 91. Selim
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="91. Selim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="91. Selim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="91. Selim", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="91. Selim", Formulapage!I6:I=id)), "")))

# 92. Harun
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="92. Harun", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="92. Harun", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="92. Harun", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="92. Harun", Formulapage!I6:I=id)), "")))

# 93. Melbrone Proropertiz Limited
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="93. Melbrone Proropertiz Limited", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="93. Melbrone Proropertiz Limited", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="93. Melbrone Proropertiz Limited", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="93. Melbrone Proropertiz Limited", Formulapage!I6:I=id)), "")))

# 94. Kawsar ( Gutuliya)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="94. Kawsar ( Gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="94. Kawsar ( Gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="94. Kawsar ( Gutuliya)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="94. Kawsar ( Gutuliya)", Formulapage!I6:I=id)), "")))

# 95. Abdus Sobahan
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="95. Abdus Sobahan", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="95. Abdus Sobahan", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="95. Abdus Sobahan", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="95. Abdus Sobahan", Formulapage!I6:I=id)), "")))

# 96. Morshed / Nuru Member
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="96. Morshed / Nuru Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="96. Morshed / Nuru Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="96. Morshed / Nuru Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="96. Morshed / Nuru Member", Formulapage!I6:I=id)), "")))

# 97. Jakir Bhuiyan / Amir
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="97. Jakir Bhuiyan / Amir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="97. Jakir Bhuiyan / Amir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="97. Jakir Bhuiyan / Amir", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="97. Jakir Bhuiyan / Amir", Formulapage!I6:I=id)), "")))

# 98. Rasel / Lutfur rahman
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="98. Rasel / Lutfur rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="98. Rasel / Lutfur rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="98. Rasel / Lutfur rahman", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="98. Rasel / Lutfur rahman", Formulapage!I6:I=id)), "")))

# 99. Zaman/ Samad(New)
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="99. Zaman/ Samad(New)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="99. Zaman/ Samad(New)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="99. Zaman/ Samad(New)", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="99. Zaman/ Samad(New)", Formulapage!I6:I=id)), "")))

# 100. Almas Mia / Monir Member
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="100. Almas Mia / Monir Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="100. Almas Mia / Monir Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="100. Almas Mia / Monir Member", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="100. Almas Mia / Monir Member", Formulapage!I6:I=id)), "")))

# 101. Awlad/Sojib Hossen
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="101. Awlad/Sojib Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="101. Awlad/Sojib Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="101. Awlad/Sojib Hossen", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="101. Awlad/Sojib Hossen", Formulapage!I6:I=id)), "")))

# 102. Nihar / Suruj Ali
 =MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!E6:E, Formulapage!B6:B="102. Nihar / Suruj Ali", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!F6:F, Formulapage!B6:B="102. Nihar / Suruj Ali", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(TEXTJOIN("/", TRUE, FILTER(Formulapage!G6:G, Formulapage!B6:B="102. Nihar / Suruj Ali", Formulapage!I6:I=id)), "")))	=MAP(FILTER(E6:E, E6:E<>""), LAMBDA(id, IFERROR(sum(FILTER(Formulapage!J6:J, Formulapage!B6:B="102. Nihar / Suruj Ali", Formulapage!I6:I=id)), "")))




