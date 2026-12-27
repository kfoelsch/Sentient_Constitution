<!-- locale: zh -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 恢复范围与持续复发限制

恢复不等于自动宽恕、删除记录或以贡献抵销。部分完成仅在剩余保护充分时才可支持缩小锁定范围。救济完成不消除预防需要。若救济完成后同一伤害或模式经核实再次发生，或经核实的复发风险仍在，可依[§3.2 预防——一般持续限制](core_12.000_violation_consequences.md#32-prevention--general-standing-locks)设定或维持一般地位锁定（复发持续锁定）。这并非独立锁定类型，仍须满足[§4 限制的设计与执行](core_12.000_violation_consequences.md#4-lock-design-and-enforcement)。论坛服务、利益相关者参与、机构权力及反宪制信任锁定的特别恢复规则优先于本一般规则。解散重组锁定遵循[§4.2 永久限制](#42-permanent-locks)的永久性规则。
