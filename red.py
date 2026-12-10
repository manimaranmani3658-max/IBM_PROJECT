{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 63,
   "id": "58db121d",
   "metadata": {},
   "outputs": [
    {
     "ename": "IndentationError",
     "evalue": "expected an indented block (3884050073.py, line 33)",
     "output_type": "error",
     "traceback": [
      "\u001b[1;36m  File \u001b[1;32m\"C:\\Users\\MCA\\AppData\\Local\\Temp\\ipykernel_12980\\3884050073.py\"\u001b[1;36m, line \u001b[1;32m33\u001b[0m\n\u001b[1;33m    if not Stack.is_empty():\u001b[0m\n\u001b[1;37m    ^\u001b[0m\n\u001b[1;31mIndentationError\u001b[0m\u001b[1;31m:\u001b[0m expected an indented block\n"
     ]
    }
   ],
   "source": [
    "\n",
    "    class stack:\n",
    "        def init_(self):\n",
    "            self.items=[]\n",
    "            def is_empty(self):\n",
    "                return self.items==[]\n",
    "            def push(self,data):\n",
    "                say.items.append(data)\n",
    "                def pop(self):\n",
    "                    if not say.is_empty():\n",
    "                        return self.items.pop()\n",
    "                    else:\n",
    "                        return \"stack is empty\"\n",
    "                    def peek(self):\n",
    "                        if not self.is_empty():\n",
    "                            return self.items[-1]\n",
    "                        else:\n",
    "                            return \"stack is empty\"\n",
    "                        def display(self):\n",
    "                            if not self.is_empty():\n",
    "                                print(\"stack element (top to bottom):\")\n",
    "                                for items in reveresed (self.items):\n",
    "                                    print(items)\n",
    "                            else:\n",
    "                                print (\"Stack is empty\")\n",
    "                                def insert_at_bottom(stack,element):\n",
    "                                    if Stack.is_empty():\n",
    "                                                stack.push(element)\n",
    "                                    else:\n",
    "                                          temp=stack.pop()\n",
    "                                          insert_at_bottom(stack,elements)\n",
    "                                          stack.push(temp)\n",
    "                                          def reverse_stack_recursive(stack):\n",
    "                                    if not Stack.is_empty():\n",
    "                                            temp=stack.pop()\n",
    "                                            reverse_stack_recursion(stack)\n",
    "                                            insert_at_bottom(stack,temp)\n",
    "\n",
    "\n",
    "\n",
    "def_name_==\"_main_\":\n",
    "    my stack=stack()\n",
    "    my_stack.push(10)\n",
    "    my_stack.push(20)\n",
    "    my_stack.push(30)\n",
    "    my_stack.push(40)\n",
    "    print(\"original stack:\")\n",
    "    my_stack.display()\n",
    "    reverse_stack_recursive(my_stack)\n",
    "    print(\"\\nReversed stack:\")\n",
    "    my_stack.display()\n",
    "    print(\"\\npop operation :\",my_stack.pop())\n",
    "    print(\"peek operation  my_stack.peek())\n",
    "    print(\"is stack empty?\",my_stack_is_empty())\n",
    "                                                                \n",
    "                                                               \n",
    "                                                    "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d89e7886",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1782daa2",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a26c2ea8",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "aee5dd2f",
   "metadata": {},
   "outputs": [],
   "source": [
    "\n"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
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
   "version": "3.9.13"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
