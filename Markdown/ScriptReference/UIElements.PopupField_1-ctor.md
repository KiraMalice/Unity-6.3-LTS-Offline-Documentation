---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PopupField_1-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PopupField_1-ctor.html"
source_sha256: e4cc020924340abd84124b4754c7226b1fe1f24f83500e5fae7048bf44ad1f6a
---

# PopupField<T0> Constructor

## Declaration

```csharp
public PopupField<T0>();
```

### Description

Construct a PopupField.

---

## Declaration

```csharp
public PopupField<T0>(string label);
```

### Description

Construct a PopupField.

---

## Declaration

```csharp
public PopupField<T0>(List<T> choices,
T defaultValue,
Func<T,string> formatSelectedValueCallback,
Func<T,string> formatListItemCallback);
```

### Description

Construct a PopupField.

---

## Declaration

```csharp
public PopupField<T0>(string label,
List<T> choices,
T defaultValue,
Func<T,string> formatSelectedValueCallback,
Func<T,string> formatListItemCallback);
```

### Description

Construct a PopupField.

---

## Declaration

```csharp
public PopupField<T0>(List<T> choices,
int defaultIndex,
Func<T,string> formatSelectedValueCallback,
Func<T,string> formatListItemCallback);
```

### Description

Construct a PopupField.

---

## Declaration

```csharp
public PopupField<T0>(string label,
List<T> choices,
int defaultIndex,
Func<T,string> formatSelectedValueCallback,
Func<T,string> formatListItemCallback);
```

### Description

Construct a PopupField.
