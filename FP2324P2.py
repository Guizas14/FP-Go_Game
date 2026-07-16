# This is the Python script for your project
alfa = 'ABCDEFGHIJKLMNOPQRS'


def cria_intersecao(col,lin):
    '''
    str×int → intersecao
    A função recebe um caracter correspondente a uma coluna e um inteiro correspondente a uma linha
    e devolve a interseção formada por ambos.
    Caso os argumentos sejam inválidos, a função gera um erro. 
    '''
    if not (type(col)==str and len(col)==1 and col in alfa and type(lin)==int and 1<=lin<=19):
        raise ValueError('cria_intersecao: argumentos invalidos')   
    return (col,lin) 



def obtem_col(i):
    '''
    intersecao → str
    A função recebe uma interseção como argumento e devolve a sua coluna.
    '''
    return i[0]

def obtem_lin(i):
    '''
    intersecao → int
    A função recebe uma interseção como argumento e devolve a sua linha.
    '''
    return i[1]



def eh_intersecao(arg): 
    '''
    universal → booleano
    A função recebe um argumento e devolve True caso
    o seu argumento seja umm TAD interseção, caso contrário devolve False
    '''
    if not (type(arg)==tuple and len(arg)==2 and len(arg[0])==1 and type(arg[0])==str):  
        return False
    if not (arg[0] in alfa and type(arg[1])==int and 1<=arg[1]<=19):
        return False    
    return True



def intersecoes_iguais(i1,i2):
    '''
    universal×universal → booleano
    A função recebe dois argumentos e devolve True apenas se ambos
    forem interseções e se forem iguais, caso contrário devolve False
    '''
    return eh_intersecao(i1) and eh_intersecao(i2) and i1==i2


def intersecao_para_str(i):
    '''
    intersecao → str
    A função recebe um argumento e devolve a cadeia de caracteres que o representa
    '''
    return f'{obtem_col(i)}' + f'{obtem_lin(i)}'

def str_para_intersecao(s):
    '''
    str → intersecao
    A função recebe um argumento e devolve a interseção representada pelo mesmo
    '''
    return cria_intersecao(s[0] , int(s[1:])) 
                   


def obtem_intersecoes_adjacentes(i,l): 
    '''
    intersecao×intersecao → tuplo
    A função recebe dois argumentos e devolve um tuplo com as
    interseções adjacentes ao primeiro argumento de acordo com
    a ordem de leitura. O segundo argumento corresponde à
    interseção superior direita do tabuleiro.
    '''
                                    
    tuplo = ()     
    #string de letras desde 'A' até à letra da coluna de l                     
    letras = alfa[:alfa.index(obtem_col(l))+1]  

    #interseção de baixo
    if obtem_lin(i)-1>=1:
        tuplo += (cria_intersecao(obtem_col(i) , obtem_lin(i)-1),)

    #letra à esquerda
    if alfa.index(obtem_col(i))-1>=0 and alfa[ alfa.index(obtem_col(i)) -1] in letras:   
        tuplo += (cria_intersecao(alfa[alfa.index(obtem_col(i)) -1] , obtem_lin(i)),)

    #interseção da direita
    if alfa.index(obtem_col(i))+1 <= 18 and alfa[alfa.index(obtem_col(i))+1] in letras :
        tuplo += (cria_intersecao(alfa[alfa.index(obtem_col(i))+1] , obtem_lin(i)),)

    #interseção de baixo
    if obtem_lin(i)+1 <= obtem_lin(l): 
        tuplo += (cria_intersecao(obtem_col(i) , obtem_lin(i)+1),)
    return tuplo



def ordena_intersecoes(t):
    '''
    tuplo → tuplo
    A função devolve o tuplo de interseções do seu argumento 
    ordenadas de acordo com a ordem de leitura
    '''
    return tuple(sorted(t, key=lambda x: (obtem_lin(x) , obtem_col(x))))


def cria_pedra_branca():
    '''
    {} → pedra
    A função devolve uma pedra pertencente ao jogador branco
    (representada internamente pelo número 1)
    '''
    return 1
def cria_pedra_preta():
    '''
    {} → pedra
    A função devolve uma pedra pertencente ao jogador preto
    (representada internamente pelo número 2)   
    '''
    return 2 
def cria_pedra_neutra():
    '''
    {} → pedra
    A função devolve uma pedra neutra
    (representada internamente pelo número 0)     
    '''
    return 0 
    


def eh_pedra(arg):
    '''
    universal → booleano
    A função devolve True caso o seu argumento seja um TAD pedra,
    caso contrário devolve False
    '''
    return type(arg)==int and (arg==1 or arg==2 or arg==0)


def eh_pedra_branca(p):
    '''
    pedra → booleano
    A função devolve True caso o seu argumento seja uma pedra
    do jogador branco, caso contrário devolve False
    '''
    return type(p)==int and p==1

def eh_pedra_preta(p):
    '''
    pedra → booleano
    A função devolve True caso o seu argumento seja uma pedra
    do jogador preto, caso contrário devolve False
    '''
    return type(p)== int and p==2



def pedras_iguais(p1,p2):
    '''
    universal × universal → booleano
    A função recebe dois argumentos e devolve True caso ambos
    sejam pedras e iguais entre si, caso contrário devolve False
    '''
    return eh_pedra(p1) and eh_pedra(p2) and p1==p2 


def pedra_para_str(p):
    '''
    pedra → str
    A função recebe uma pedra e devolve a cadeia de
    caracteres que representa o seu jogador
    ('O','X' ou '.' para pedras do jogador branco,
     preto ou neutras, respetivamente)
    '''
    if eh_pedra_branca(p):
        return 'O'
    elif eh_pedra_preta(p):
        return 'X'
    return '.'


def eh_pedra_jogador(p):
    '''
    pedra → booleano
    A função recebe uma pedra e devolve True caso esta
    pertença a um jogador, caso contrário devolve False 
    '''
    return eh_pedra_branca(p) or eh_pedra_preta(p)





def cria_goban_vazio(n):
    '''
    int → goban
    A função recebe um inteiro "n" como argumento e 
    devolve um goban de tamanho nxn sem interseções ocupadas
    Caso o seu argumento seja inválido, a função gera um erro
    '''
    if not (type(n)==int and (n==9 or n==13 or n==19)):
        raise ValueError('cria_goban_vazio: argumento invalido')
    goban = {}
    for i in range(1,n+1): 
        for j in range(n): 
            goban[cria_intersecao(alfa[j],i)] = cria_pedra_neutra()
    return goban



def cria_goban(n,ib,ip): 
    '''
    int×tuplo×tuplo → goban
    A função recebe três argumentos e devolve um goban 
    com as dimensões do primeiro argumento (nxn) com
    as interseções dos segundo e terceiro argumentos 
    ocupadas por pedras brancas e pretas, respetivamente
    Caso os argumentos sejam inválidos, a função gera um erro
    
    '''
    if not (type(n)==int and (n==9 or n==13 or n==19) and type(ib)==tuple and type(ip)==tuple): 
        raise ValueError('cria_goban: argumentos invalidos')
    
    goban = cria_goban_vazio(n)
    for i in ib:
        if not eh_intersecao_valida(goban,i):
            raise ValueError('cria_goban: argumentos invalidos')
        if i in ip or ib.count(i)!=1:
            raise ValueError('cria_goban: argumentos invalidos')                 
            
    for i in ip:
        if not eh_intersecao_valida(goban,i):
            raise ValueError('cria_goban: argumentos invalidos')
        if i in ib or ip.count(i)!=1:
            raise ValueError('cria_goban: argumentos invalidos') 

    for j in ib:
        goban[j] = cria_pedra_branca()
    for k in ip:
        goban[k] = cria_pedra_preta()
    return goban


def cria_copia_goban(t):
    '''
    goban → goban
    A função recebe um goban como argumento 
    e devolve uma cópia do mesmo
    '''
    copia = {}
    for i in t:
        copia[i] = t[i]   
    return copia 



def obtem_ultima_intersecao(g): 
    '''
    goban → intersecao
    A função recebe um goban como argumento e 
    devolve a interseção do seu canto superior direito
    '''
# cria uma lista com as chaves ordenadas por ordem de leitura e obtem o último elemento
    return list(ordena_intersecoes(g.keys()))[-1] 


def obtem_pedra(g,i):
    '''
    goban×intersecao → pedra
    A função recebe dois argumentos (g,i) e devolve
    a pedra na interseção i do goban g.
    Se  interseção não estiver ocupada, é devolvida uma 
    pedra neutra
    '''
    return g[i] 


def obtem_cadeia(g,i):
    '''
    goban×intersecao → tuplo
    A função recebe dois argumentos (g,i) e devolve o tuplo 
    formado pelas interseções, em ordem de leitura, das pedras
    da mesma cor que formam a cadeia que passa por i.
    Se a interseção i não estiver ocupada, devolve a cadeia
    de interseções livres
    ''' 
    cadeia = (i,) # tuplo que irá conter todas as interseções da cadeia
    ultima = obtem_ultima_intersecao(g)
    adj = [i] # lista que conterá as interseções adjacentes das interseções vistas,
              # e que será modificado ao longo do ciclo
    while len(adj)>0:
        for j in obtem_intersecoes_adjacentes(adj[0],ultima):
            # se as pedras adjacentes forem da mesma cor que a pedra de i, pertencem à mesma cadeia
            if pedras_iguais(obtem_pedra(g,j) , obtem_pedra(g,i)) and j not in cadeia:
                cadeia += (j,)
                adj += [j]
        del adj[0]
    return ordena_intersecoes(cadeia)


def coloca_pedra(g,i,p):
    '''
    goban×intersecao×pedra → goban
    A função recebe três argumentos (g,i,p) e modifica
    destrutivamente o goban g colocando a pedra do jogador p na
    interseção i, devolvendo o próprio goban
    '''
    g[i] = p
    return g  

def remove_pedra(g,i):
    '''
    goban×intersecao → goban
    A função recebe dois argumentos (g,i) e modifica destrutivamente
    o goban g removendo a pedra da interseção i e devolve o próprio goban
    '''
    g=coloca_pedra(g,i,cria_pedra_neutra())
    return g

def remove_cadeia(g,t):
    '''
    goban×tuplo → goban
    A função recebe dois argumentos (g,t) e modifica destrutivamente 
    o goban g removendo as pedras das interseções do tuplo t
    e devolve o próprio goban 
    '''
    for i in t:    
        g=remove_pedra(g,i)
    return g



def eh_goban(arg): 
    '''
    universal → booleano
    A função devolve True caso o seu argumento seja um TAD goban,
    caso contrário devolve False
    '''
                          # verifica se o tamanho de arg corresponde ao tamanho de um tabuleiro go
    if not (type(arg)==dict and (len(arg)==81 or len(arg)==169 or len(arg)==361) ):
        return False
    
    for i in arg:
        if not eh_intersecao_valida(arg,i):
            return False 
    return True


def eh_intersecao_valida(g,i): 
    '''
    goban×intersecao → booleano
    A função recebe dois argumentos (g,i) e devolve True caso
    i seja uma interseção válida dentro do goban g, caso contrário
    devolve False

    '''
    if not isinstance(i,tuple):
        return False
    
    if not eh_intersecao(i): 
        return False
              
    if not alfa.index(obtem_col(i))<=alfa.index(obtem_col(obtem_ultima_intersecao(g))):
        return False
    elif not 1<=obtem_lin(i)<=obtem_lin(obtem_ultima_intersecao(g)):
        return False
    return True



def gobans_iguais(g1,g2):
    '''
    universal×universal → booleano
    A função recebe dois argumentos e devolve True caso ambos 
    sejam gobans e iguais entre si, caso contrário devolve False
    '''
    if not (eh_goban(g1) and eh_goban(g2)):
        return False
    if len(g1) != len(g2):
        return False
    
    ultima = obtem_ultima_intersecao(g1)
    # ciclo para obter todas as interseções do tabuleiro 
    for k in range(1,obtem_lin(ultima)+1):
        for i in range(obtem_lin(ultima)):
            intersecao = cria_intersecao(alfa[i],k)
            # se as pedras da mesma interseção de ambos os tabuleiros não forem iguais, devolve False
            if not pedras_iguais(obtem_pedra(g1,intersecao) , obtem_pedra(g2,intersecao)):
                return False
    return True



def goban_para_str(g): 
    '''
    goban → str
    A função recebe um goban e devolve a cadeia de caracteres que o representa
    '''
    #1ª linha
    string = '  '
    
    #indice da coluna da ultima interseção
    ultima_letra=alfa.index(obtem_col(obtem_ultima_intersecao(g))) 
    for i in range(ultima_letra+1):
        string += f' {alfa[i]}'
    string += '\n'

    #Linhas do meio
    # (cada passsagem pelo ciclo for corresponderá ao preenchimento de uma linha)
    for i in range(ultima_letra+1 , 0 , -1):
        if i>=10: # início de cada linha
            string += f'{i}'
        else:
            string += f' {i}'

        for j in g:
            #se o número da linha da interseção for igual à variável de controlo,
            #a linha da string é preenchida, caso contrário o ciclo quebra e será preenchida a próxima linha
            if obtem_lin(j) == i:
                string += f' {pedra_para_str(obtem_pedra(g , j))}'        

        if i>=10: # final de cada linha
            string += f' {i}'
        else:
            string += f'  {i}'
        string += '\n'

    # ultima linha
    string += '  '
    for i in range(ultima_letra+1):
        string += f' {alfa[i]}'

    return string

        

def obtem_territorios(g):
    '''
    goban → tuplo
    A função recebe um goban e devolve o tuplo formado pelos
    tuplos com as interseções que formam cada território do goban
    ordenadas por ordem de leitura do tabuleiro Go e os territórios ordenados por 
    ordem de leitura da primeira interseção do território
    '''
    territorios = ()
    intersecoes_vistas = ()
    ultima = obtem_ultima_intersecao(g)
    
    for k in range(1,obtem_lin(ultima)+1):
        for i in range(obtem_lin(ultima)):
            intersecao = cria_intersecao(alfa[i],k)  
            if intersecao not in intersecoes_vistas:
                obter = obtem_cadeia(g,intersecao)
                if not eh_pedra_jogador(obtem_pedra(g,intersecao)) and obter not in territorios:
                    territorios += (obter,) 
                intersecoes_vistas += obter     
    return territorios 




def obtem_adjacentes_diferentes(g,t):
    '''
    goban×tuplo → tuplo
    A função recebe dois argumentos (g,t) e devolve o tuplo formado 
    pelas interseções adjacentes às interseções do tuplo t:
    a) livres, se as interseções do tuplo t estiverem ocupadas por pedras de jogador;
    b) ocupadas por pedras de jogador, se as interseções do tuplo t forem livres.
    '''
    adjacentes = () 
    ultima = obtem_ultima_intersecao(g)
    for i in t:
        for j in obtem_intersecoes_adjacentes(i, ultima):
            # a) 
            if eh_pedra_jogador(obtem_pedra(g,i)):    
                if not eh_pedra_jogador(obtem_pedra(g,j)) and j not in adjacentes:
                    adjacentes += (j,)
            # b)
            else:
                if eh_pedra_jogador(obtem_pedra(g,j)) and j not in adjacentes: 
                    adjacentes += (j,)
    return ordena_intersecoes(adjacentes)




def jogada(g,i,p):
    '''
    goban×intersecao×pedra → goban
    A função recebe três argumentos (g,i,p) e modifica destrutivamente 
    o goban g colocando a pedra do jogador p na interseção i, removendo
    todas as pedras do jogador contrário que pertencem a cadeias adjacentes 
    a i sem liberdades e devolve o próprio goban
    '''
    coloca_pedra(g,i,p) 
    #obtem as pedras adjacentes de i
    for j in obtem_intersecoes_adjacentes(i , obtem_ultima_intersecao(g)): 
        # caso a pedra adjacente pertennça ao aversário da pedra i
        if eh_pedra_jogador(obtem_pedra(g,j)) and not pedras_iguais(p , obtem_pedra(g,j)): 
            cadeia_j = obtem_cadeia(g,j)
            # se uma cadeia não possuir nenhuma interseção adjacente livre, a cadeia é removida
            if len(obtem_adjacentes_diferentes(g,cadeia_j)) == 0:
                remove_cadeia( g , cadeia_j) 
    return g
      



def obtem_pedras_jogadores(g):
    '''
    goban → tuplo
    A função recebe um goban e devolve o tuplo de dois inteiros 
    correspondentes ao número de interseções ocupadas por pedras 
    do jogador branco e preto, respetivamente
    '''
    brancas = 0
    pretas = 0 
    ultima = obtem_ultima_intersecao(g)

    for k in range(1,obtem_lin(ultima)+1):
        for i in range(obtem_lin(ultima)):
            intersecao = cria_intersecao(alfa[i],k)   
            if eh_pedra_branca(obtem_pedra(g,intersecao)):
                brancas += 1
            elif eh_pedra_preta(obtem_pedra(g,intersecao)):
                pretas += 1
    return (brancas , pretas)



def calcula_pontos(g):
    '''
    goban → tuple
    A função recebe um goban e devolve o tuplo de dois inteiros
    com as pontuações dos jogadores branco e preto, respetivamente
    '''
    pontos_b = obtem_pedras_jogadores(g)[0] 
    pontos_p = obtem_pedras_jogadores(g)[1]

    for i in obtem_territorios(g):
        adjacentes = obtem_adjacentes_diferentes(g,i)   
      #caso todas as interseções adjacentes a um território sejam brancas  #( all(()) == True )
        if all(eh_pedra_branca(obtem_pedra(g,j)) for j in adjacentes) and len(adjacentes)!=0: 
            pontos_b += len(i) #soma a quantidade de interseções do território
      
      #caso todas as interseções adjacentes a um território sejam pretas
        elif all(eh_pedra_preta(obtem_pedra(g,j)) for j in adjacentes) and len(adjacentes)!=0: 
            pontos_p += len(i)               

    return (pontos_b , pontos_p)



def eh_jogada_legal(g,i,p,l):
    '''
    goban×intersecao×pedra×goban → booleano
    A função recebe quatro argumentos(g,i,p,l) e devolve True se a pedra p
    colocada na interseção i do goban g for uma jogada legal, caso contrário
    devolve False, considerando que l é o estado do tabuleiro de Go que não 
    pode ser obtido após a resolução da jogada.
    '''
    
    if not eh_intersecao_valida(g,i):  
        return False
    
    #caso haja uma pedra na interseção           
    if eh_pedra_jogador( obtem_pedra(g,i)):
        return False
    
    copia = cria_copia_goban(g)
    jogada(copia,i,p)

    # Regra do Suicídio (nao pode ficar sem liberdades após a resolução da jogada)     
    if not any(not eh_pedra_jogador(j) for j in obtem_adjacentes_diferentes(copia , obtem_cadeia(copia,i))):
        return False

    # o estado do tabuleiro não pode ter ocorrido anteriormente
    if gobans_iguais(copia , l): 
        return False
    return True



def turno_jogador(g,p,l):
    '''
    goban×pedra×goban → booleano
    A função recebe três argumentos (g,p,l) e oferece ao jogador da pedra p a opção
    de passar ou de colocar a pedra numa interseção. Se o jogador passar ('P'), 
    a função devolve False, caso contrário, se a jogada for legal, a função 
    devolve True e modifica destrutivamente o goban g, considerando que l é o estado
    do tabuleiro de Go que não pode ser obtido após a resolução da jogada.     
    '''
    valor = False
    while not valor:
        resposta = input(f"Escreva uma intersecao ou 'P' para passar [{pedra_para_str(p)}]:")
        if resposta == 'P': 
            valor = True
            return False
        
        try:
            resposta=str_para_intersecao(resposta)
        except ValueError:
            valor = False   

        if eh_intersecao_valida(g,resposta) and eh_jogada_legal(g,resposta,p,l):
                jogada(g,resposta,p)
                valor = True 
                return True  


def go(n,tb,tp):
    '''
    Esta é função principal e que permite jogar um jogo completo do Go.
    A função recebe três argumentos (n,tb.tp) e cria um tabuleiro
    Go de dimensões nxn com as interseções dos tuplos tb e tp 
    (potencialmente vazios) preenchidas por pedras brancas e pretas, respetivamente.
    Caso os argumentos sejam inválidos, a função gera um erro.
    '''

    try:
        if not type(n)==int or not n in [9,13,19] or not type(tb)==tuple or not type(tp)==tuple:
            raise ValueError('go: argumentos invalidos')
        
        b = ()
        p = ()
        for i in tb:
            b += (str_para_intersecao(i),)
        for i in tp:
            p += (str_para_intersecao(i),)
    
        goban = cria_goban(n,b,p) 

        pontos0 = calcula_pontos(goban)
        print(f'Branco (O) tem {pontos0[0]} pontos')
        print(f'Preto (X) tem {pontos0[1]} pontos')
        print(goban_para_str(goban))
        copia1 = cria_copia_goban(goban)
        copia2 = cria_copia_goban(goban) 
        passar = 0
        
        while passar<2:     
        # Turno do jogador preto
            if not turno_jogador(goban , cria_pedra_preta() , copia1):
                passar += 1
            else:
                passar = 0


            pontos1 = calcula_pontos(goban)
            print(f'Branco (O) tem {pontos1[0]} pontos')
            print(f'Preto (X) tem {pontos1[1]} pontos')

            print(goban_para_str(goban))
            copia1 = cria_copia_goban(goban)
            if passar == 2:
                return calcula_pontos(goban)[0] >= calcula_pontos(goban)[1]

        # Turno do jogador branco
            if not turno_jogador(goban , cria_pedra_branca() , copia2):
                passar += 1
            else:
                passar = 0


            pontos2 = calcula_pontos(goban)
            print(f'Branco (O) tem {pontos2[0]} pontos')
            print(f'Preto (X) tem {pontos2[1]} pontos')
            print(goban_para_str(goban))
            copia2 = cria_copia_goban(goban)

        return calcula_pontos(goban)[0] >= calcula_pontos(goban)[1]
    
    except (ValueError,TypeError,OSError,IndexError):
        raise ValueError('go: argumentos invalidos')
