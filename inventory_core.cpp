// Defence Inventory System - C++ DSA module
// Demonstrates a custom HashTable, Binary Search Tree and Merge Sort.
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

struct Entry {
    int id;
    string name;
    int quantity;
};

class HashTable {
    static const int SIZE = 101;
    vector<pair<int, Entry>> table[SIZE];
    int hashFunction(int key) { return key % SIZE; }
public:
    void insert(const Entry& e) {
        int index = hashFunction(e.id);
        for (auto& p : table[index]) {
            if (p.first == e.id) { p.second = e; return; }
        }
        table[index].push_back({e.id, e});
    }
    bool search(int id, Entry& result) {
        int index = hashFunction(id);
        for (auto& p : table[index]) {
            if (p.first == id) { result = p.second; return true; }
        }
        return false;
    }
};

struct Node {
    Entry data;
    Node *left, *right;
    Node(Entry e): data(e), left(nullptr), right(nullptr) {}
};
class BST {
    Node* root = nullptr;
    Node* insertNode(Node* n, Entry e) {
        if (!n) return new Node(e);
        if (e.id < n->data.id) n->left = insertNode(n->left,e);
        else if (e.id > n->data.id) n->right = insertNode(n->right,e);
        return n;
    }
    void inorder(Node* n) {
        if (!n) return;
        inorder(n->left);
        cout << "ID " << n->data.id << " | " << n->data.name
             << " | Qty " << n->data.quantity << '\n';
        inorder(n->right);
    }
public:
    void insert(Entry e) { root = insertNode(root,e); }
    void displaySorted() { inorder(root); }
};

void merge(vector<Entry>& a, int l, int m, int r) {
    vector<Entry> left(a.begin()+l,a.begin()+m+1), right(a.begin()+m+1,a.begin()+r+1);
    int i=0,j=0,k=l;
    while(i<(int)left.size() && j<(int)right.size())
        a[k++] = left[i].quantity <= right[j].quantity ? left[i++] : right[j++];
    while(i<(int)left.size()) a[k++]=left[i++];
    while(j<(int)right.size()) a[k++]=right[j++];
}
void mergeSort(vector<Entry>& a,int l,int r) {
    if(l>=r) return;
    int m=l+(r-l)/2;
    mergeSort(a,l,m); mergeSort(a,m+1,r); merge(a,l,m,r);
}

int main() {
    vector<Entry> stock = {
        {104,"First Aid Kit",45}, {101,"Radio Set",12},
        {103,"Field Tent",7}, {102,"Water Container",30}
    };
    cout << "DEFENCE INVENTORY SYSTEM - C++ DSA MODULE\n\n";
    HashTable ht;
    BST tree;
    for (const auto& e : stock) { ht.insert(e); tree.insert(e); }

    cout << "1) HashTable search for ID 102:\n";
    Entry found;
    if (ht.search(102,found))
        cout << found.name << " | quantity: " << found.quantity << "\n";
    else cout << "Item not found\n";

    cout << "\n2) Binary Search Tree (in-order by ID):\n";
    tree.displaySorted();

    cout << "\n3) Merge Sort (quantity ascending):\n";
    mergeSort(stock,0,(int)stock.size()-1);
    for (const auto& e : stock)
        cout << e.name << " : " << e.quantity << '\n';
    return 0;
}
