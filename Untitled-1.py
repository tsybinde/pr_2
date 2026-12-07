{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 12,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "2\n",
      "54\n",
      "459\n",
      "17\n",
      "27.0\n",
      "Обработано число: 2 54\n",
      "-5\n",
      "12\n",
      "15\n",
      "5\n",
      "3.0\n",
      "Обработано число: -5 12\n"
     ]
    },
    {
     "ename": "ValueError",
     "evalue": "not enough values to unpack (expected 2, got 1)",
     "output_type": "error",
     "traceback": [
      "\u001b[31m---------------------------------------------------------------------------\u001b[39m",
      "\u001b[31mValueError\u001b[39m                                Traceback (most recent call last)",
      "\u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[12]\u001b[39m\u001b[32m, line 2\u001b[39m\n\u001b[32m      1\u001b[39m \u001b[38;5;28;01mwhile\u001b[39;00m \u001b[38;5;28;01mTrue\u001b[39;00m:\n\u001b[32m----> \u001b[39m\u001b[32m2\u001b[39m     a,b = input().split()\n\u001b[32m      3\u001b[39m     \u001b[38;5;66;03m# if user_input.lower() == 'выход':\u001b[39;00m\n\u001b[32m      4\u001b[39m     \u001b[38;5;66;03m#     break\u001b[39;00m\n\u001b[32m      5\u001b[39m     sum=\u001b[32m0\u001b[39m\n",
      "\u001b[31mValueError\u001b[39m: not enough values to unpack (expected 2, got 1)"
     ]
    }
   ],
   "source": [
    "while True:\n",
    "    a,b = input().split()\n",
    "    # if user_input.lower() == 'выход':\n",
    "    #     break\n",
    "    sum=0\n",
    "    n=0\n",
    "    \n",
    "    raw = a,b  # сохраняем исходное значение\n",
    "    # clean = user_input.strip()  # пробуем убрать пробелы по краям\n",
    "\n",
    "    try:\n",
    "        a = int(a)\n",
    "        b = int(b)\n",
    "        print(a)\n",
    "        print(b)\n",
    "\n",
    "    except ValueError as e:\n",
    "        print(\"--- ДЕТАЛИ ОШИБКИ ---\")\n",
    "        print(f\"Исходный ввод (как ввёл пользователь): {raw!r}\")\n",
    "        print(f\"Текст ошибки от Python:           {e}\")\n",
    "        print(\"---------------------\")\n",
    "        continue\n",
    "    for i in range(a,b):\n",
    "        if i%3==0:\n",
    "            sum=sum+i\n",
    "            n=n+1\n",
    "    print(sum)      \n",
    "    print(n)  \n",
    "    print(sum/n)\n",
    "    print(\"Обработано число:\", a,b)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 69,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['Ivan', 'Masha', 'Sasha', 'Olga']\n",
      "['Ivan', 'Masha', 'Sasha', 'Olga', 'O', 'l', 'g', 'a']\n"
     ]
    }
   ],
   "source": [
    "students = ['Ivan', 'Masha', 'Sasha']\n",
    "students += ['Olga']\n",
    "print(students)\n",
    "students += 'Olga'\n",
    "print(students)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 47,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "7"
      ]
     },
     "execution_count": 47,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "7\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 73,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[1, 2, 3]\n",
      "[1, 2, 3]\n",
      "[1, 10, 3]\n",
      "[1, 10, 3]\n",
      "[20, 10, 3]\n",
      "[20, 10, 3]\n",
      "[5, 6]\n",
      "[20, 10, 3]\n"
     ]
    }
   ],
   "source": [
    "a = [1, 2, 3]\n",
    "b = a\n",
    "print(a)\n",
    "print(b)\n",
    "\n",
    "a[1] = 10\n",
    "print(a)\n",
    "print(b)\n",
    "\n",
    "b[0] = 20\n",
    "print(a)\n",
    "print(b)\n",
    "\n",
    "a = [5, 6]\n",
    "print(a)\n",
    "print(b)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 16,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1 33 "
     ]
    }
   ],
   "source": [
    "b=input()\n",
    "b=b.split()\n",
    "L=len(b)\n",
    "b.sort()\n",
    "x=[]\n",
    "for i in range(L - 1):         \n",
    "    if b[i] == b[i + 1] and b[i] not in x:\n",
    "       \n",
    "            x.append(b[i])\n",
    "\n",
    "            print(b[i], end=' ')  \n",
    "    \n",
    "        \n",
    "    \n",
    "        \n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 24,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Variable   Type    Data/Info\n",
      "----------------------------\n",
      "L          int     7\n",
      "b          list    n=7\n",
      "first      int     7\n",
      "i          int     5\n",
      "second     int     6\n",
      "x          list    n=2\n"
     ]
    }
   ],
   "source": [
    "%whos\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 39,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1\n",
      "3\n",
      "6\n",
      "5\n",
      "3\n",
      "18\n"
     ]
    }
   ],
   "source": [
    "sum=int(input())\n",
    "sum_kv=0\n",
    "a=0\n",
    "while sum != 0:\n",
    "    sum=sum+a\n",
    "    print(sum)\n",
    "    sum_kv=sum_kv+a*a\n",
    "\n",
    "    a=int(input())\n",
    "    if (a+sum)==0:\n",
    "        print(sum_kv)\n",
    "        break    \n",
    "\n",
    "    \n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1 2 2 3 3 3 4\n"
     ]
    }
   ],
   "source": [
    "len_num=int(input())\n",
    "x=[]\n",
    "if len_num==1:\n",
    "    print(len_num)\n",
    "len_num=len_num-1\n",
    "for i in range(1,len_num):\n",
    "    for j in range(1,i+1):\n",
    "        if len(x)>len_num:\n",
    "            break\n",
    "        else:\n",
    "            x.append(i)\n",
    "print(*x) "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 40,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0 6\n"
     ]
    }
   ],
   "source": [
    "\n",
    "\n",
    "a=0\n",
    "lst = list(map(int, input().split()))\n",
    "x = int(input())\n",
    "\n",
    "indices = [i for i, val in enumerate(lst) if val == x]\n",
    "\n",
    "if indices:\n",
    "    print(*indices)\n",
    "else:\n",
    "    print(\"Отсутствует\")\n",
    "  "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.7"
  },
  "orig_nbformat": 4
 },
 "nbformat": 4,
 "nbformat_minor": 2
}
