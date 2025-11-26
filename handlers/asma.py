from aiogram import types, Dispatcher

ASMA = """
1. Alloh                        
2. Ar-Rahmon
3. Ar-Rahim
4. Al-Malik
5. Al-Quddus
6. As-Salom
7. Al-Mu’min
8. Al-Muhaymin
9. Al-Aziz
10. Al-Jabbor
11. Al-Mutakabbir
12. Al-Xoliq
13. Al-Bori’
14. Al-Musavvir
15. Al-G‘offor
16. Al-Qahhor
17. Al-Vahhob
18. Ar-Razzoq
19. Al-Fattoh
20. Al-Alim
21. Al-Qobiz
22. Al-Bosit
23. Al-Xofiz
24. Ar-Rofi‘
25. Al-Mu‘izz
26. Al-Muzill
27. As-Sami‘
28. Al-Basir
29. Al-Hakam
30. Al-Adl
31. Al-Latif
32. Al-Xobir
33. Al-Halim
34. Al-Azim
35. Al-G‘ofur
36. Ash-Shakur
37. Al-Aliyy
38. Al-Kabir
39. Al-Hafiz
40. Al-Muqit
41. Al-Hasib
42. Al-Jalil
43. Al-Karim
44. Ar-Raqib
45. Al-Mujib
46. Al-Vosi‘
47. Al-Hakim
48. Al-Vadud
49. Al-Majid
50. Al-Ba‘s
51. Ash-Shohid
52. Al-Haqq
53. Al-Vakil
54. Al-Qaviy
55. Al-Matin
56. Al-Valiy
57. Al-Hamid
58. Al-Muhsi
59. Al-Mubdi‘
60. Al-Mu‘id
61. Al-Muhiy
62. Al-Mumit
63. Al-Hayy
64. Al-Qayyum
65. Al-Vojid
66. Al-Majid
67. Al-Vohid
68. As-Somad
69. Al-Qodir
70. Al-Muqtadir
71. Al-Muqaddim
72. Al-Muaxxir
73. Al-Avval
74. Al-Ohir
75. Az-Zohir
76. Al-Botin
77. Al-Valiy
78. Al-Muta‘oliy
79. Al-Barr
80. At-Tavvob
81. Al-Muntaqim
82. Al-‘Afuww
83. Ar-Ra’uf
84. Molik-ul-Mulk
85. Zul-Jaloli val-Ikrom
86. Al-Muqsit
87. Al-Jomi‘
88. Al-G‘aniy
89. Al-Mug‘niy
90. Al-Mani‘
91. Ad-Dor
92. An-Nofi‘
93. An-Nur
94. Al-Hodiy
95. Al-Badi‘
96. Al-Baqiy
97. Al-Voris
98. Ar-Rashid
99. As-Sobur
"""

async def send_asma(message: types.Message):
    await message.answer(ASMA, parse_mode="Markdown")

def register_asma_handlers(dp: Dispatcher):
    dp.message.register(send_asma, lambda msg: msg.text == "Asma-ul-Husna")
