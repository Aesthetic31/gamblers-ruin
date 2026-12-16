import numpy as np
import random as rd
import matplotlib.pyplot as plt

def simulate_round(p):
    U = rd.random()
    return U<p 

def simulate_game(i,N,p):
    gambler = i
    Bank = N-i
    games = 0

    while(gambler != 0 and gambler != N): 
        if(simulate_round(p)):
            Bank-=1
            gambler+=1
        else:
            Bank+=1
            gambler-=1

        games+=1

    return games,gambler==0

def monte_carlo(i,N,p,M):
    bankruptcy = 0
    games = []
    for _ in range(M):
        game,bankrupt = simulate_game(i,N,p)
        games.append(game)
        if(bankrupt): bankruptcy+=1

    ruin = bankruptcy/M

    return ruin,games


def show_histogram(data):

    plt.hist(data,bins=50,density=True,histtype='bar',edgecolor='black') 
    plt.xlabel("Number of Rounds")
    plt.ylabel("Probablity Density")

    plt.title("Distribution of Termination Time")
    plt.savefig("../results/Distribution_of_Termination_Time.png",dpi=300, bbox_inches='tight')
    plt.show()

def main():
    
    i = int(input("Enter gambler's initial capital (i): "))
    N = int(input("Enter total capital (N): "))
    p = float(input("Enter probability of winning (p): "))
    M = int(input("Enter number of simulations (M): "))
    if N <= 0 or not (0 <= i <= N) or not (0 <= p <= 1) or M <= 0:
        raise ValueError("Invalid parameters")

    prob, duration = monte_carlo(i,N,p,M)
    
    print("\n--- Simulation Results ---")
    print(f"Estimated probability of bankruptcy: {prob}")
    print("Estimated expected duration: ",np.mean(duration))
    print("Estimated varience of duration: ",np.var(duration))
    print("Estimated std of duration: ",np.std(duration))
    show_histogram(duration)
    
if __name__ == "__main__":
    main()
    
