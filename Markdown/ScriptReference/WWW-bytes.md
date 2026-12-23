---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-bytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-bytes.html"
source_sha256: 80373985b50c76876ff8548ba91debb6f196adc926caa35268ab6d5e7b720dde
---

**Method group is Obsolete**

# [WWW](WWW.md).bytes

## Declaration

```csharp
Obsolete 

public byte[] bytes;
```

### Description

Returns the contents of the fetched web page as a byte array (Read Only).

If the object has not finished downloading the data, it will return an empty byte array.
Use isDone or `yield` to see if the data is available.
