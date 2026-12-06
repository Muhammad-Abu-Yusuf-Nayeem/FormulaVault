=QUERY(
  REDUCE(
    {"","","","","","","","","","","","","","",""},
    SEQUENCE(102,1,11,4),
    LAMBDA(acc,c,
      VSTACK(
        acc,
        HSTACK(
          Kandail!A6:J3930,
          ARRAYFORMULA(IF(ROW(Kandail!A6:A3930)>0,INDEX(Kandail!A4:PB4,c),"")),
          CHOOSECOLS(Kandail!A6:PB3930,c,c+1,c+2,c+3)
        )
      )
    )
  ),
  "SELECT * WHERE Col12 IS NOT NULL OR Col13 IS NOT NULL OR Col14 IS NOT NULL OR Col15 IS NOT NULL",
  0
)