---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AddComponentMenu-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AddComponentMenu-ctor.html"
source_sha256: bd422b0a252bae5d83d0e2ee825a509a33c721052b7217f7a48f78e566a58c42
---

# AddComponentMenu Constructor

## Declaration

```csharp
public AddComponentMenu(string menuName);
```

## Declaration

```csharp
public AddComponentMenu(string menuName,
int order);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menuName | The path to the component. |
| order | Where in the component menu to add the new item. |

### Description

Add an item in the Component menu.

The script will be placed in the component menu according to `menuName`. For example, if the `menuName` is "Rendering/DoSomething" the new menu will be called DoSomething and appear as a child of the `Rendering` group in the `Components` menu.
If `menuName` is "" or starts with "/" the component will be hidden from the menu.   
Lower order values place the new item higher to the top of the Component menu.
