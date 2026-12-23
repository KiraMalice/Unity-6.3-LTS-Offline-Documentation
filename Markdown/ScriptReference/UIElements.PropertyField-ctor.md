---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PropertyField-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PropertyField-ctor.html"
source_sha256: ad5915a69df93c4e2d23aaef42abff22a3cb749e96708af4301bb0448c1beec8
---

# PropertyField Constructor

## Declaration

```csharp
public PropertyField();
```

### Description

PropertyField constructor.

You will still have to call Bind() on the PropertyField afterwards.

---

## Declaration

```csharp
public PropertyField(SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | Providing a SerializedProperty in the construct just sets the bindingPath. You will still have to call Bind() on the PropertyField afterwards. |

### Description

PropertyField constructor.

You will still have to call Bind() on the PropertyField afterwards.

---

## Declaration

```csharp
public PropertyField(SerializedProperty property,
string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | Providing a SerializedProperty in the construct just sets the bindingPath. You will still have to call Bind() on the PropertyField afterwards. |
| label | Optionally overwrite the property label. |

### Description

PropertyField constructor.

You will still have to call Bind() on the PropertyField afterwards.
