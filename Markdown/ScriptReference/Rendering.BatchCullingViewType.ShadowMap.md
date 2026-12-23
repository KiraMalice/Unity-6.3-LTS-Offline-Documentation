---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingViewType.ShadowMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingViewType.ShadowMap.html"
source_sha256: 7cb8bb927b1f0c847c60f96905984831c4a48b9dd46b7c0800fa317d61fce358
---

**Method group is Obsolete**

#

### Description

A shadow map is requesting culling. When there is a shadow-casting Light, Unity calls the `OnPerformCulling()` callback with the `BatchCullingViewType.Light` type once, and then calls that callback with the `BatchCullingViewType.ShadowMap` type once per shadow cascade or face.
