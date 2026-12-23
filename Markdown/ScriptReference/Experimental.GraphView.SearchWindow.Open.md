---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.SearchWindow.Open.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.SearchWindow.Open.html"
source_sha256: 5f89e619517888a6cc53bb68f4629b962c18f4dd7a58c5336b678a61d8d0d658
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [SearchWindow](Experimental.GraphView.SearchWindow.md).Open

## Declaration

```csharp
public static bool Open(Experimental.GraphView.SearchWindowContext context,
T provider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Structure of parameters that configure the search window. |
| provider | Reference to the object that provides the search results. |

### Returns

**bool**
Returns true if the window opens successfully. Returns false otherwise.

### Description

Opens the search window above the Graph.

The provider object must be of type ScriptableObject for the search window to maintain the its reference after a domain reload. For example, you can use your own instance of an EditorWindow subclass.
