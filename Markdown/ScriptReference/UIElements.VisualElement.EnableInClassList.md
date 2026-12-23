---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.EnableInClassList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.EnableInClassList.html"
source_sha256: 9d9cdfcbd08e94551768dfec63b8874671fa5b65eea6df2fb35b05be92298b96
---

# [VisualElement](UIElements.VisualElement.md).EnableInClassList

## Declaration

```csharp
public void EnableInClassList(string className,
bool enable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| className | The name of the class to enable or disable. |
| enable | A boolean flag that adds or removes the class name from the class list. If true, EnableInClassList adds the class name to the class list. If false, EnableInClassList removes the class name from the class list. |

### Description

Enables or disables the class with the given name.

If enable is true, EnableInClassList adds the class name to the class list. If enable is false, EnableInClassList removes the class name from the class list.
