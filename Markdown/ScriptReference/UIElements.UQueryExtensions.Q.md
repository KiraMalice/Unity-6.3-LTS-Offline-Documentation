---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryExtensions.Q.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryExtensions.Q.html"
source_sha256: 5886e8db8388c312f749ded9b734b7cbd7b60bf4cea8657765ac6035667e3c6f
---

# [UQueryExtensions](UIElements.UQueryExtensions.md).Q

## Declaration

```csharp
public static T Q(UIElements.VisualElement e,
string name,
params string[] classes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |
| name | If specified, will select elements with this name. |
| classes | If provided, it selects elements with all the specified classes (case sensitive, to be distinguished from Type). |

### Returns

**T**
The first element matching all the criteria, or null if none was found.

### Description

Convenience overload, shorthand for `Query<T>().Build().First().`

---

## Declaration

```csharp
public static UIElements.VisualElement Q(UIElements.VisualElement e,
string name,
params string[] classes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |
| name | If specified, will select elements with this name. |
| classes | If provided, it selects elements with all the specified classes (case sensitive, to be distinguished from Type). |

### Returns

**VisualElement**
The first element matching all the criteria, or null if none was found.

### Description

Convenience overload, shorthand for `Query<T>().Build().First().`

---

## Declaration

```csharp
public static T Q(UIElements.VisualElement e,
string name,
string className);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |
| name | If specified, will select elements with this name. |
| className | If provided, it selects elements with the specified class (case sensitive, to be distinguished from Type). |

### Returns

**T**
The first element matching all the criteria, or null if none was found.

### Description

Convenience overload, shorthand for `Query<T>().Build().First().`

---

## Declaration

```csharp
public static UIElements.VisualElement Q(UIElements.VisualElement e,
string name,
string className);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |
| name | If specified, will select elements with this name. |
| className | If provided, it selects elements with the specified class (case sensitive, to be distinguished from Type). |

### Returns

**VisualElement**
The first element matching all the criteria, or null if none was found.

### Description

Convenience overload, shorthand for `Query<T>().Build().First().`
