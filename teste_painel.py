from streamlit.testing.v1 import AppTest
a=AppTest.from_file('app.py').run(timeout=30)
for cost,expected in [(25456,'Validar Maceió sem compromisso comercial'),(25457,'Preservar capacidade')]:
 a.number_input[0].set_value(cost).run(timeout=30)
 assert not a.exception
 assert a.metric[-1].value=='R$ 25.456'
 assert any(expected in item.value for item in a.markdown)
print('OK teto inteiro e decisão')
