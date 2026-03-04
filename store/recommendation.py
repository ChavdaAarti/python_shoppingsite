import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .models import Product

def get_recommendations(product_id):

    products = Product.objects.all()
    data = []

    for p in products:
        data.append({
            'id': p.id,
            'description': p.description
        })

    df = pd.DataFrame(data)

    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(df['description'])

    cosine_sim = cosine_similarity(tfidf_matrix)

    index = df[df['id'] == product_id].index[0]

    similarity_scores = list(enumerate(cosine_sim[index]))
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    similar_indices = [i[0] for i in similarity_scores[1:5]]

    recommended_ids = df.iloc[similar_indices]['id'].tolist()

    return Product.objects.filter(id__in=recommended_ids)