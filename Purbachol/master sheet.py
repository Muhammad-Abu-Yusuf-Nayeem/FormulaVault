# combines data from  'DataFromWeb Power' and 'DataFromWeb Subkabla', into a single array.  where column X has the value 'Unique'


=VSTACK(
  IFNA(QUERY('DataFromWeb Power'!C3:X,"SELECT C,D,E,F,G,H,K,L,M,Q,R,S WHERE X = 'Unique'",0),{"","","","","","","","","","","",""}),
  IFNA(QUERY('DataFromWeb Subkabla'!C3:X,"SELECT C,D,E,F,G,H,K,L,M,Q,R,S WHERE X = 'Unique'",0),{"","","","","","","","","","","",""})
)

=VSTACK(
  IFNA(QUERY('DataFromWeb Power'!C3:X,"SELECT T,I,J,O,N,P,U,V WHERE X = 'Unique'",0),{"","","","","","","",""}),
  IFNA(QUERY('DataFromWeb Subkabla'!C3:X,"SELECT T,I,J,O,N,P,U,V WHERE X = 'Unique'",0),{"","","","","","","",""})
)