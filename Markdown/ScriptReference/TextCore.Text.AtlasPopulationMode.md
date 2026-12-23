---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.Text.AtlasPopulationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.Text.AtlasPopulationMode.html"
source_sha256: fd6493fe09759ad68a4ade9fa1a171bf9794bc6b1ff8f3c888f6191d87eee841
---

# AtlasPopulationMode

enumeration

## Declaration

```csharp

```

### Description

Options to specify the atlas population mode, which defines the type of font asset.

### Properties

| Property | Description |
| --- | --- |
| [Static](TextCore.Text.AtlasPopulationMode.Static.md) | Static font assets offer the best performance of any font asset type. You create and pre-populate them in the Editor.They cannot be modified at runtime. A static font asset is standalone. Its source font file is not included in builds. |
| [Dynamic](TextCore.Text.AtlasPopulationMode.Dynamic.md) | Dynamic font assets can be populated at runtime, but incur a higher performance overhead than static font assets. A dynamic font asset depends on its source font file, which is included in builds. |
| [DynamicOS](TextCore.Text.AtlasPopulationMode.DynamicOS.md) | Dynamic OS font assets provide the same functionality and performance as dynamic font assets. In the Editor, a Dynamic OS font asset depends on its source font file. For a Dynamic OS font asset to work in a build, the target platform must contain its source font file. |
