=QUERY(IMPORTRANGE("https://docs.google.com/spreadsheets/d/1qaev4o6_0gA_fiqivmqhVM-pSHI5cWw61_OU1pqC5Aw/edit?gid=1242528886#gid=1242528886&fvid=55085091","'Client Registration list'!A5:Ad"),"select Col2,Col3,Col4,Col14,Col15,Col19,Col20,Col22,Col23,Col24,Col25,Col26,Col27,Col28,Col29 where Col29 is not null",0)

=QUERY('Common File'!A6:AD,"SELECT Col2,Col3,Col4,Col14,Col15,Col19,Col20,Col22,Col23,Col24,Col25,Col26,Col27,Col28,Col29 WHERE Col29 IS NOT NULL",0)

=CHOOSECOLS(FILTER('Common File'!A6:AD,'Common File'!AC6:AC<>""),2,3,4,14,15,19,20,22,23,24,25,26,27,28,29)
