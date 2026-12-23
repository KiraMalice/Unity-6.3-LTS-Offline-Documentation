---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildFailedException-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildFailedException-ctor.html"
source_sha256: 7a24ea9d716e848132c1ba35f443e60a912222e708496bfc18d3470000831c4a
---

# BuildFailedException Constructor

## Declaration

```csharp
public BuildFailedException(string message);
```

## Declaration

```csharp
public BuildFailedException(Exception innerException);
```

### Parameters

| Parameter | Description |
| --- | --- |
| message | A string of text describing the error that caused the build to fail. |
| innerException | The exception that caused the build to fail. |

### Description

Constructs a BuildFailedException object.
