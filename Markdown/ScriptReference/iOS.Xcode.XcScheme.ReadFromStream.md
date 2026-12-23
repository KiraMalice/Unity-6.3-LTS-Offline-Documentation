---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.XcScheme.ReadFromStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.XcScheme.ReadFromStream.html"
source_sha256: c01371c18cdcbc483356b6ac44365e712652987bb034c3cfed349c661e92680d
---

# [XcScheme](iOS.Xcode.XcScheme.md).ReadFromStream

## Declaration

```csharp
public void ReadFromStream(TextReader tr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tr | The project contents. |

### Description

Reads the scheme from the given text reader.

The existing values of this XcScheme instance are discarded and replaced with the values read from the text reader.
