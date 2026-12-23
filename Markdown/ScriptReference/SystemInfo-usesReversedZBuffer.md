---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-usesReversedZBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-usesReversedZBuffer.html"
source_sha256: cd3193aa5abcf3695bbdad677de3b740a79c1c8c5608bf58689ba504b52cd6fb
---

# [SystemInfo](SystemInfo.md).usesReversedZBuffer

## Declaration

```csharp
public static bool usesReversedZBuffer;
```

### Description

This property is true if the current platform uses a reversed depth buffer (where values range from 1 at the near plane and 0 at far plane), and false if the depth buffer is normal (0 is near, 1 is far). (Read Only)

Additional resources: [Platform differences](../Manual/SL-PlatformDifferences.md).
