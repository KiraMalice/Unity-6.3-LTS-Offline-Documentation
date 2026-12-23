---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject-ctor.html"
source_sha256: c167a3fabd37e0aae7ae5a5ae72d85764734cfee430bbb82ba7607517cbf539d
---

# SerializedObject Constructor

## Declaration

```csharp
public SerializedObject(Object obj);
```

### Description

Create SerializedObject for inspected object.

Additional resources: [Update](SerializedObject.Update.md).

---

## Declaration

```csharp
public SerializedObject(Object[] objs);
```

### Description

Create SerializedObject for inspected object.

Additional resources: [Update](SerializedObject.Update.md).

---

## Declaration

```csharp
public SerializedObject(Object obj,
Object context);
```

### Description

Create SerializedObject for inspected object by specifying a context to be used to store and resolve ExposedReference types.

---

## Declaration

```csharp
public SerializedObject(Object[] objs,
Object context);
```

### Description

Create SerializedObject for inspected object by specifying a context to be used to store and resolve ExposedReference types.
