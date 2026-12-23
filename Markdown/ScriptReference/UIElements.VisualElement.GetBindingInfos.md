---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.GetBindingInfos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.GetBindingInfos.html"
source_sha256: 2fbe48e134197c00561e9545ccff91e5dbd5212f49fb9f5d75053bb0b5a8e414
---

# [VisualElement](UIElements.VisualElement.md).GetBindingInfos

## Declaration

```csharp
public IEnumerable<BindingInfo> GetBindingInfos();
```

### Returns

**IEnumerable<BindingInfo>**
The bindings information.

### Description

Gets information on all the bindings of the current element.

The order in which the binding information is returned is undefined.

---

## Declaration

```csharp
public void GetBindingInfos(List<BindingInfo> bindingInfos);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bindingInfos | A list to contain the binding infos. |

### Description

Gets information on all the bindings of the current element.

The order in which the binding information is returned is undefined.
