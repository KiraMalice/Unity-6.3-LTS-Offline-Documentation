---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ProcessService.ReadParameter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ProcessService.ReadParameter.html"
source_sha256: 437961bef2ce8d4983e2eee8865575f17f10560c17d0eae9dd405bca165dcc08
---

# [ProcessService](MPE.ProcessService.md).ReadParameter

## Declaration

```csharp
public static string ReadParameter(string paramName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| paramName | Specific name of a command line parameter. |

### Returns

**string**
The parameter value. If empty, the parameter wasn't used on the command line.

### Description

A utility function to read command line arguments passed to the current process.
