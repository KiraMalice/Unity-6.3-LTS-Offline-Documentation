---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/build-deterministic-builds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/build-deterministic-builds.html"
source_sha256: f35f046b7422d3f6babf8884f0a90be64cf105aad00758246c2952a68190fd9d
---

# Deterministic builds

Deterministic builds produce identical output when given the same source code, assets, and build settings. This consistency is essential for reliable deployment pipelines, debugging, and collaborative development.

In Unity, many factors can introduce non-deterministic behavior, which causes builds to vary.

| **Topic** | **Description** |
| --- | --- |
| **[Introduction to deterministic builds](build-deterministic-builds-introduction.md)** | Understand deterministic builds and common factors that can cause build variations. |
| **[Editor scripts determinism](build-deterministic-editor-scripts.md)** | Create reliable build scripts that produce consistent results. |
| **[AssetBundle and Addressables determinism](build-deterministic-assetbundles-addressables.md)** | Configure AssetBundle and Addressables builds for deterministic output. |

## Additional resources

- [Asset import determinism](build-deterministic-assets.md)
- [Customize the build pipeline](build-customize-build-pipeline.md)
- [Introduction to Unity Accelerator](UnityAccelerator.md)
- [Use AssetBundles to load assets at runtime](assetbundles-section.md)
- [Managing assets at runtime](assets-managing-runtime.md)
- [Import Activity window](ImportActivityWindow.md)
