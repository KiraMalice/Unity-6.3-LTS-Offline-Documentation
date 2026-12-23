---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PBXProject-unityPostprocessTargetPhonyBuildPhaseName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PBXProject-unityPostprocessTargetPhonyBuildPhaseName.html"
source_sha256: b91d391be1647a72fb435f5327707cec2c5e5eb0a55377883ab197011810e735
---

# [PBXProject](iOS.Xcode.PBXProject.md).unityPostprocessTargetPhonyBuildPhaseName

## Declaration

```csharp
public string unityPostprocessTargetPhonyBuildPhaseName;
```

### Description

The name of the placeholder build phase, which Unity adds to indicate a place to add **post-processing** actions.

Any build phases added after the placeholder build phase can safely assume that the target is built. For example, Unity adds symbols processing afterwards, which requires Application/Framework to be fully built.
