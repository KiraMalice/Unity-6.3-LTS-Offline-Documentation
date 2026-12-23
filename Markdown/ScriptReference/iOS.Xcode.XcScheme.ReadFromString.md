---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.XcScheme.ReadFromString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.XcScheme.ReadFromString.html"
source_sha256: 7ef0126cc126dd14513bd8b4af3f10e7af9561cb8382a9d6918076759166bbb8
---

# [XcScheme](iOS.Xcode.XcScheme.md).ReadFromString

## Declaration

```csharp
public void ReadFromString(string text);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | A string containing a properly formatted XcScheme plist document. |

### Description

Reads the scheme from the given string.

The existing values of this XcScheme instance are discarded and replaced with the values in the string.
