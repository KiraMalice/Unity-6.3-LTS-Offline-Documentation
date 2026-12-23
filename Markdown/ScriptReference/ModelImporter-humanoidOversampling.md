---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-humanoidOversampling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-humanoidOversampling.html"
source_sha256: beddb74e7c348c1e9450dec0a64a2261ee57c1a5c203813a43f48cfa9265960e
---

# [ModelImporter](ModelImporter.md).humanoidOversampling

## Declaration

```csharp
public ModelImporterHumanoidOversampling humanoidOversampling;
```

### Description

Controls how much oversampling is used when importing humanoid animations for retargeting.

Humanoid retargeting implies resampling animations at import. By default, the sampling rate of the imported file is used. There are exceptional cases where a higher sampling rate is needed to ensure valid interpolation between original frames. Key reducing can be used on top of oversampling to reduce the size of the final produced clip. Key reducing will not remove keys where tighter interpolation is needed.
