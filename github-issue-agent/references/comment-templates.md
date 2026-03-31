# Issue Comment Templates

## Valid issue (work starting)

```markdown
Hi,

I've reviewed this issue and determined it is **valid**. I'll be working on this shortly.

**Rationale:**
{reason}

**Planned approach:**
{brief approach description}

Working branch: `issue/{N}-{slug}`
I'll keep this issue updated with progress.
```

---

## Invalid issue (closing)

```markdown
Thank you for the report.

After reviewing this issue, I've determined it **cannot be addressed** at this time.

**Reason:**
{reason}

{optional additional guidance}

If you have additional information that changes this assessment, please open a new issue.
Closing this issue. Thank you!
```

---

## Duplicate issue (canonical issue comment)

```markdown
This issue covers the same ground as the following issues, which are being consolidated here:

- #{N1}: {title}
- #{N2}: {title}

Additional context from each:
{brief summary of each duplicate's key details}
```

## Duplicate issue (issues being closed)

```markdown
Duplicate of #{canonical issue number}

This issue covers the same topic as #{canonical}. Progress will be tracked there.
```
