;#---------------------
;#  CTF: qual o valor final de r10?
;#  
;#---------------------
.intel_syntax noprefix
.global _start
.text

_start:
  mov rdi, 1
  lea rsi, hello_string
  mov rdx, 28
  call print
  
  call operacoes_secretas
  
  ;# Set up arguments for exit function
  xor rdi, rdi
  call exit

print:
  push rbp
  mov rbp, rsp
  mov rax, 1
  syscall
  pop rbp
  ret


exit:
  push rbp
  mov rbp, rsp
  mov rax, 60
  syscall
  pop rbp
  ret
  
operacoes_secretas:
  push r10
  push r11
  
  mov r10, 0x67
  mov r11, 0x3F
  
  add r10, 0x13
  sub r11, 0x21
  xor r10, r11
  shl r10, 1   # qual será o valor ?
  
  pop r11
  pop r10
  ret
  
.data
hello_string:
  .asciz "Hello, world from kaskafta!\n"
  

