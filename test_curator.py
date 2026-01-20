# test_curator.py

from app.services.process_curator import curate_digests

if __name__ == "__main__":
    result = curate_digests(hours=24)
    print("\n=== Curation Results ===")
    print(f"Total digests: {result['total']}")
    print(f"Ranked: {result['ranked']}")
    print("Top 10 Articles:")
    for article in result.get("articles", [])[:10]:
        print(f"- Digest ID: {article['digest_id']}, Rank: {article['rank']}, Score: {article['relevance_score']:.1f}")
