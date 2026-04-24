# 🧠 Git Detached HEAD (Type 1 – Safe)

## 📌 What is HEAD?

* `HEAD` is a pointer that refers to the **current working commit**
* Normally:

  ```
  HEAD → main → latest commit
  ```

---

## 📌 What is Detached HEAD?

* When `HEAD` points **directly to a commit instead of a branch**
* Happens when you checkout a commit using its hash

```
HEAD → commit-2   (detached)
main → commit-3
```

---

## ✅ Type 1: Safe Detached HEAD

### 🔹 Use Case

* Viewing old code
* Debugging previous versions
* Comparing changes

---

## 🔄 Workflow

### Step 1: Check commits

```
git log --oneline
```

---

### Step 2: Move to old commit

```
git checkout <commit-id>
```

👉 Now you are in **Detached HEAD**

---

### Step 3: Verify state

```
git branch
```

Output:

```
* (HEAD detached at <commit-id>)
  main
```

---

### Step 4: Check old code

```
cat app.py
```

👉 You will see older version of code

---

### Step 5: Return to main branch

```
git switch main
```

---

### Step 6: Verify latest code

```
cat app.py
```

👉 You will see latest version again

---

## 🧠 Key Concept

```
Before:
HEAD → main → commit-3 → commit-2 → commit-1

During:
HEAD → commit-2 (detached)

After:
HEAD → main → commit-3
```

---

## ⚠️ Important Rule

```
No commit in detached → SAFE
Commit in detached → Can lose work
```

---

## 🔥 Summary

* Detached HEAD is **not dangerous by default**
* It is useful for **exploration**
* Only becomes risky when you **commit without creating a branch**
