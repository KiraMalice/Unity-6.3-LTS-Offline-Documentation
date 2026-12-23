---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelectorHandlerWithLabelsAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelectorHandlerWithLabelsAttribute-ctor.html"
source_sha256: b113ac0afd781ce16aaee7274f1ec585aae39b786458e1f5fa4072d5f224e005
---

**Removed**

# ObjectSelectorHandlerWithLabelsAttribute Constructor

## Declaration

```csharp
Obsolete 


public ObjectSelectorHandlerWithLabelsAttribute(params string[] labels);
```

## Declaration

```csharp
Obsolete 


public ObjectSelectorHandlerWithLabelsAttribute(bool matchAll,
params string[] labels);
```

### Parameters

| Parameter | Description |
| --- | --- |
| labels | An array of strings that represents the different labels to use as constraints. |
| matchAll | This parameter specifies whether all labels must match, or only one of them must be present. |

### Description

Constructor used to declare the SearchService.ObjectSelectorHandlerWithLabelsAttribute on a field.

The "labels" parameter represents the labels to use as constraints. If there is more than one label, an Asset needs to have all the labels for the object selector to display it. If you set the "matchAll" parameter to false to disable this, only one label must be present.
