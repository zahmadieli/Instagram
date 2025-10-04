import networkx as nx
import matplotlib.pyplot as plt


G = nx.Graph()

edges = [
    ("#climatechange", "#sustainability"),
    ("#climatechange", "#savetheplanet"),
    ("#sustainability", "#gogreen"),
    ("#savetheplanet", "#zerowaste"),
    ("#climatechange", "#gogreen"),
]
G.add_edges_from(edges)

degree_centrality = nx.degree_centrality(G)


top_hashtags = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:5]


hashtags, scores = zip(*top_hashtags)
plt.figure(figsize=(8, 5))
plt.barh(hashtags, scores, color="seagreen")
plt.gca().invert_yaxis()
plt.xlabel("Degree Centrality")
plt.title("Top Hashtags by Degree Centrality")
plt.tight_layout()

plt.savefig("top_hashtags.png", format="png")
plt.show()
