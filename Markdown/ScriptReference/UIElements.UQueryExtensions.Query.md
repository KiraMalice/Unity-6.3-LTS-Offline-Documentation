---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryExtensions.Query.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryExtensions.Query.html"
source_sha256: 328df273908474d17837d9b401187a268013aff1a1086e2f413a5039c7a1fed6
---

# [UQueryExtensions](UIElements.UQueryExtensions.md).Query

## Declaration

```csharp
public static UQueryBuilder<VisualElement> Query(UIElements.VisualElement e,
string name,
params string[] classes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |
| name | If specified, will select elements with this name. The default value is `null`. |
| classes | If provided, it selects elements with all the specified classes (case sensitive, to be distinguished from Type). |

### Returns

**UQueryBuilder<VisualElement>**
QueryBuilder configured with the associated selection rules.

### Description

Initializes a QueryBuilder with the specified selection rules.

---

## Declaration

```csharp
public static UQueryBuilder<VisualElement> Query(UIElements.VisualElement e,
string name,
string className);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |
| name | If specified, will select elements with this name. The default value is `null`. |
| className | If provided, it selects elements with the specified class (case sensitive, to be distinguished from Type). The default value is `null`. |

### Returns

**UQueryBuilder<VisualElement>**
QueryBuilder configured with the associated selection rules.

### Description

Initializes a QueryBuilder with the specified selection rules.

---

## Declaration

```csharp
public static UQueryBuilder<T> Query(UIElements.VisualElement e,
string name,
params string[] classes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |
| name | If specified, will select elements with this name. The default value is `null`. |
| classes | If provided, it selects elements with all the specified classes (case sensitive, to be distinguished from Type). |

### Returns

**UQueryBuilder<T>**
QueryBuilder configured with the associated selection rules.

### Description

Initializes a QueryBuilder with the specified selection rules.

---

## Declaration

```csharp
public static UQueryBuilder<T> Query(UIElements.VisualElement e,
string name,
string className);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |
| name | If specified, will select elements with this name. The default value is `null`. |
| className | If provided, it selects elements with the specified class (case sensitive, to be distinguished from Type). The default value is `null`. |

### Returns

**UQueryBuilder<T>**
QueryBuilder configured with the associated selection rules.

### Description

Initializes a QueryBuilder with the specified selection rules.

---

## Declaration

```csharp
public static UQueryBuilder<VisualElement> Query(UIElements.VisualElement e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | Root VisualElement on which the selector will be applied. |

### Returns

**UQueryBuilder<VisualElement>**
QueryBuilder configured with the associated selection rules.

### Description

Initializes a QueryBuilder with the specified selection rules.
