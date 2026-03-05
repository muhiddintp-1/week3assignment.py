opening_credit_str=input('Enter opening tab credit: $')
print()
opening_credit=float(opening_credit_str)
is_vip = opening_credit >= 50.0
print(f'Welcome! Opening credit: ${opening_credit:.2f}')
if is_vip is True:
    print('Customer tier: VIP')
else:
    print('Customer tier: Regular')
tab_total=opening_credit
while True:
    print('\n[1] Add item  [2] Remove item  [3] Check tab  [4] Close tab')
    choice=int(input('Your choice: '))
    if choice == 1:
        cost=float(input('Enter item cost: $'))
        if cost <=0:
            print('Cost cannot be negative')
        else:
            tab_total +=cost
            print(f'Item added. Tab total: ${tab_total:.2f}')
    elif choice == 2:
        cost=float(input('Enter item cost to remove: $'))
        if cost <=0:
            print('Invalid amount. Please enter a positive value.')
        elif cost > tab_total:
            print(f'Cannot remove: amount exceeds current tab of: ${tab_total:.2f}')
        else:
            tab_total -=cost
            print(f'Item removed. Tab total: {tab_total:.2f}')
    elif choice == 3:
        print(f'Current tab total: ${tab_total}')
    elif choice == 4:
        print(f'Tab closed. Final total: ${tab_total:.2f}. See you next time!')
        break
    else:
        print('Invalid choice. Please enter 1, 2, 3, or 4.')
        