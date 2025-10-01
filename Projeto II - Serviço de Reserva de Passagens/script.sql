create table horarios(
	horario_id serial primary key,
	linha varchar(60) not null,
	origem varchar(30) not null,
	destino varchar(30) not null,
	dia_semana varchar(30) not null,
	hora time not null
);

insert into horarios (linha,origem,destino,dia_semana,hora) values
					 ('SM/NH', 'Novo Hamburgo', 'Santa Maria', 'Segunda-Feira', '10:30'),
					 ('SM/NH', 'Novo Hamburgo', 'Santa Maria', 'Terça-Feira', '14:30'),
					 ('SM/NH', 'Novo Hamburgo', 'Santa Maria', 'Segunda,quartas, sextas', '12:30'),
					 ('POA/NH', 'Porto Alegre', 'Novo Hamburgo', 'Sexta-Feira', '20:30'),
					 ('POA/NH', 'Porto Alegre', 'Novo Hamburgo', 'Quinta-Feira', '14:30'),
					 ('POA/NH', 'Porto Alegre', 'Novo Hamburgo', 'Sexta-Feira', '18:30');

select * from horarios;