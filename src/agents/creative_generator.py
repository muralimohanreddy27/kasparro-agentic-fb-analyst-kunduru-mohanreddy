from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
class CreativeGenerator:
    def generate(self, df):
        out = []
        campaigns = df.groupby("campaign_name")
        for name, group in campaigns:
            ctr = group.ctr.mean()
            messages = group.creative_message.fillna("").astype(str).tolist()
            ideas = []
            if len(messages)>0:
                vec = TfidfVectorizer(stop_words='english', max_features=20)
                try:
                    tf = vec.fit_transform(messages)
                    terms = vec.get_feature_names_out()
                    top = terms[:10].tolist()
                    for t in top:
                        ideas.append(f"Focus on '{t}' in headline")
                except Exception:
                    for m in messages[:3]:
                        ideas.append(m[:80])
            if ctr < 0.02:
                ideas = ideas + [f"Try A/B test with benefit-led headline", "Use social-proof (reviews) in caption", "Shorten copy and add clear CTA: 'Shop Now'"]
            out.append({"campaign_name":name,"avg_ctr":float(ctr),"ideas":ideas})
        return out
