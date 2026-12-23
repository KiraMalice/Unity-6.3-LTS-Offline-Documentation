---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectNames.GetInspectorTitle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectNames.GetInspectorTitle.html"
source_sha256: 721067eadf6f43464ad8500517d2ff5bb47653cb86728ffa511243635d4e2a38
---

# [ObjectNames](ObjectNames.md).GetInspectorTitle

## Declaration

```csharp
public static string GetInspectorTitle(Object obj);
```

## Declaration

```csharp
public static string GetInspectorTitle(Object obj,
bool multiObjectEditing);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | Object to get a title from. |
| multiObjectEditing | Tells if the inspector is running multi-edit. |

### Returns

**string**
Returns the best title according to objects being inspected.

### Description

Inspector title for an object.

If an object is a script, this will return "*scriptname* (Script)", for example.  
  
Additional resources: [ObjectNames.GetClassName](ObjectNames.GetClassName.md), [ObjectNames.NicifyVariableName](ObjectNames.NicifyVariableName.md).
