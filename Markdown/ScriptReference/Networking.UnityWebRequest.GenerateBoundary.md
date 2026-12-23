---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.GenerateBoundary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.GenerateBoundary.html"
source_sha256: 2e45bf6696e0f98ff11ed2e5ef8262895178bb13dd9faaf2e6cc0b02983e4678
---

# [UnityWebRequest](Networking.UnityWebRequest.md).GenerateBoundary

## Declaration

```csharp
public static byte[] GenerateBoundary();
```

### Returns

**byte[]**
40 random bytes, guaranteed to contain only printable ASCII values.

### Description

Generate a random 40-byte array for use as a multipart form boundary.
