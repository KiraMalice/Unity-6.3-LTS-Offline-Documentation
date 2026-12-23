---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Remove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Remove.html"
source_sha256: ebc49242f029de6cc8d26e84d85844da564aca86a7526f55845887bff74004df
---

# [Progress](Progress.md).Remove

## Declaration

```csharp
public static int Remove(int id);
```

## Declaration

```csharp
public static int Remove(int id,
bool forceSynchronous);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| forceSynchronous | When you set this parameter to true it forces this method to remove the progress indicator synchronously. |

### Returns

**int**
-1 if the progress indicator is removed. Otherwise, returns the progress indicator's ID.

### Description

Finishes and removes an active progress indicator.

The progress indicator is removed on the next application tick unless it is synchronous (see [Synchronous](Progress.Options.Synchronous.md)). To force this method to remove the progress indicator synchronously, set the "forceSynchronous" parameter to true.
