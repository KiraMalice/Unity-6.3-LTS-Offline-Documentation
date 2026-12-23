---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.TryAccept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.TryAccept.html"
source_sha256: 0699f407c56746be973cc636d96b1db7874b69a78801f30daa09ad8169db167a
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).TryAccept

## Declaration

```csharp
public static bool TryAccept(Unity.Properties.IPropertyBagVisitor visitor,
ref TContainer container,
Unity.Properties.VisitParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor. |
| container | The container to visit. |
| parameters | The visit parameters to use. |

### Returns

**bool**
`true` if the visitation succeeded; `false` otherwise.

### Description

Tries to visit the specified by ref using the specified .

---

## Declaration

```csharp
public static bool TryAccept(Unity.Properties.IPropertyBagVisitor visitor,
ref TContainer container,
out Unity.Properties.VisitReturnCode returnCode,
Unity.Properties.VisitParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor. |
| container | The container to visit. |
| parameters | The visit parameters to use. |
| returnCode | When this method returns, contains the return code. |

### Returns

**bool**
`true` if the visitation succeeded; `false` otherwise.

### Description

Tries to visit the specified by ref using the specified .

---

## Declaration

```csharp
public static bool TryAccept(Unity.Properties.IPropertyVisitor visitor,
ref TContainer container,
ref Unity.Properties.PropertyPath path,
out Unity.Properties.VisitReturnCode returnCode,
Unity.Properties.VisitParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor. |
| container | The container to visit. |
| path | The property path to visit. |
| returnCode | When this method returns, contains the return code. |
| parameters | The visit parameters to use. |

### Description

Visit the specified using the specified at the given [PropertyPath](Unity.Properties.PropertyPath.md).
