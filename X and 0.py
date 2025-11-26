import tkinter as tk

LINES=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

class TicTacToe:
    def __init__(self,root):
        self.root=root; root.title("Крестики-нолики")
        self.frame=tk.Frame(root,bg="#222"); self.frame.pack(padx=8,pady=8)
        self.btn=[]; self.hum='X'; self.ai='O'; self.reset_board()
        for i in range(9):
            b=tk.Button(self.frame,text="",width=3,height=1,font=("Segoe UI",36,"bold"),
                        bg="#333",fg="#eaeaea",activebackground="#444",
                        command=lambda i=i:self.move(i))
            b.grid(row=i//3,column=i%3,padx=4,pady=4,ipadx=10,ipady=6); self.btn.append(b)
        self.lab=tk.Label(root,text="Вы играете X.",
                          font=("Segoe UI",12),fg="#ddd",bg="#222")
        self.lab.pack(fill="x",padx=8,pady=(0,8)); self.menu()

    def menu(self):
        bar=tk.Frame(self.root,bg="#222"); bar.pack(fill="x",padx=8,pady=(0,8))
        tk.Button(bar,text="Новая игра",command=self.reset,bg="#2a5",fg="white").pack(side="left")
        tk.Button(bar,text="Ход ИИ первым (X)",command=self.ai_starts,bg="#259",fg="white").pack(side="left",padx=6)

    def reset_board(self): self.b=['']*9
    def reset(self):
        self.hum,self.ai='X','O'; self.reset_board()
        for bt in self.btn: bt.config(text="",state="normal",bg="#333")
        self.lab.config(text="Вы играете X.")

    def ai_starts(self):
        self.reset_board(); self.hum,self.ai='O','X'
        for bt in self.btn: bt.config(text="",state="normal",bg="#333")
        self.lab.config(text="ИИ ходит первым крестиком (X).")
        i=self.best_move(self.b); 
        if i is not None: self.play(i,self.ai)

    def move(self,i):
        if self.b[i] or self.is_over(self.b): return
        self.play(i,self.hum)
        if not self.is_over(self.b):
            j=self.best_move(self.b)
            if j is not None: self.play(j,self.ai)

    def play(self,i,pl):
        self.b[i]=pl; self.btn[i].config(text=pl,bg="#1b9393" if pl==self.ai else "#67479a")
        w=self.winner(self.b)
        if w or self.full(self.b):
            for bt in self.btn: bt.config(state="disabled")
            if w:
                self.lab.config(text=("Победа ИИ!" if w==self.ai else "Вы победили!"))
                for a,b,c in LINES:
                    if {self.b[a],self.b[b],self.b[c]}=={w}:
                        for k in (a,b,c): self.btn[k].config(bg="#7a3" if w==self.ai else "#a33")
            else: self.lab.config(text="Ничья")

    @staticmethod
    def full(brd): return all(brd)
    @staticmethod
    def winner(brd):
        for a,b,c in LINES:
            if brd[a] and brd[a]==brd[b]==brd[c]: return brd[a]
        return None
    def is_over(self,brd): return self.winner(brd) or self.full(brd)

    # эвристика: линии без чужих фишек ценим по количеству своих
    def heuristic(self,brd):
        if self.winner(brd)==self.ai: return 100
        if self.winner(brd)==self.hum: return -100
        s=0
        for a,b,c in LINES:
            line=[brd[a],brd[b],brd[c]]
            if self.hum not in line:
                k=line.count(self.ai); s+=(1,5,20)[k] if k else 1
            if self.ai not in line:
                k=line.count(self.hum); s-=(1,5,20)[k] if k else 1
        return s

    def minimax(self,brd,depth,alpha,beta,maxing):
        w=self.winner(brd)
        if w or depth==0 or self.full(brd): return self.heuristic(brd),None
        best=None
        if maxing:
            val=-10**9
            for i in range(9):
                if not brd[i]:
                    brd[i]=self.ai
                    sc,_=self.minimax(brd,depth-1,alpha,beta,False); brd[i]=''
                    if sc>val: val,best=sc,i
                    alpha=max(alpha,val)
                    if beta<=alpha: break
            return val,best
        else:
            val=10**9
            for i in range(9):
                if not brd[i]:
                    brd[i]=self.hum
                    sc,_=self.minimax(brd,depth-1,alpha,beta,True); brd[i]=''
                    if sc<val: val,best=sc,i
                    beta=min(beta,val)
                    if beta<=alpha: break
            return val,best

    def best_move(self,brd):
        d=brd.count(''); _,i=self.minimax(brd[:],d,-10**9,10**9,True); return i

if __name__=="__main__":
    r=tk.Tk(); r.configure(bg="#222"); TicTacToe(r); r.mainloop()
