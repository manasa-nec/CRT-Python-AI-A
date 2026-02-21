from flask import Flask, request, jsonify
from models.recommender import FashionRecommender
from models.generator import OutfitGenerator

app = Flask(__name__)

recommender = FashionRecommender("data/fashion_data.csv")
generator = OutfitGenerator()

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    recs = recommender.recommend(
        data['gender'],
        data['season'],
        data['occasion']
    )
    gen_outfit = generator.generate(data)

    return jsonify({
        "recommendations": recs,
        "generated_outfit": gen_outfit
    })

if __name__ == '__main__':
    app.run(debug=True)