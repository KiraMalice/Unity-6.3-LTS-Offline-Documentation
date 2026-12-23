---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/search-index-manager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/search-index-manager.html"
source_sha256: 6eb729562d06ddbb4eec994f0caf4647d759424f6fd57f4ad5b63faf02ba87e4
---

# Introduction to search indexing

From Unity 6000.3, Unity Search uses a single search index. By default, this index excludes packages, prefab content (indexes only prefab parent), and full scene content. It also excludes properties that are common to all objects, or that for various reasons are never searched. You can add and remove properties from the exclusion list as needed.

To manage the index, refer to [Search preferences reference](preferences-search.md).

You can also use custom indexers to give the Project (asset) search provider access to more properties. A set of custom indexers is available by default; to create more, refer to [Create custom search indexers](search-custom-indexers.md).

## Additional resources

For more information, refer to the following resources:

- [Search provider reference](search-by-provider.md)
- [Create a custom search provider](create-search-provider.md)
- [Create custom search indexers](search-custom-indexers.md)
- [Search preferences reference](preferences-search.md)
