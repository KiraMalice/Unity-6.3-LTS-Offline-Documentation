---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TakeInfo-defaultClipName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TakeInfo-defaultClipName.html"
source_sha256: 6a97703626e382fe8d7b6749f4a6b4cee5b61a8ef29cd524caa9ecb51527bdfb
---

# [TakeInfo](TakeInfo.md).defaultClipName

## Declaration

```csharp
public string defaultClipName;
```

### Description

This is the default clip name for the clip generated for this take.

Normally it should be the same than [TakeInfo.name](TakeInfo-name.md) unless you are using the @ convention. In this case the default clip name should be set to the same value than the name after @ convention. Example: For Dude@run.fbx the default clip name will be run.
